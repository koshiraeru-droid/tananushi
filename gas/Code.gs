// 伏線（オンラインシェア型書店）の裏方。スタンドアロンの Apps Script。スプレッドシート「伏線_名簿・本棚・申請」を ID で開く。
// やること：
//  1. setup()            … 本棚登録フォームと申請フォームをつくり、回答先をこのスプレッドシートにし、トリガーを張る（最初に1回）
//  2. onFormSubmit(e)    … フォーム回答を「本棚」「申請」シートに整えて写し、運営にメール
//  3. doGet()            … 公開OKの本棚をJSONで返す（公式サイトの /shelves が読む）
//  4. doPost()           … Stripe の webhook。決済完了→名簿に追加＋案内メール／解約→名簿を退会に＋運営へ通知
//  5. dailyCheck()       … 毎朝：案内メール未送信・Slack未参加が3日以上の人を運営に知らせる
// 秘密はスクリプトプロパティに：STRIPE_WEBHOOK_SECRET（Stripe の署名シークレット）、API_KEY（doGet 用の合言葉。空なら誰でも読める）

const SS_ID = '1vHRPgC8AZ8zHla8Rmy0V_MpSHRG1--iSkUKJW1cARAY';
const SS = () => SpreadsheetApp.openById(SS_ID);
const sheet = (n) => SS().getSheetByName(n);
const conf = () => {
  const v = sheet('設定').getRange('A2:B20').getValues();
  const o = {};
  v.forEach(([k, val]) => { if (k) o[String(k)] = String(val || ''); });
  return o;
};
const now = () => Utilities.formatDate(new Date(), 'Asia/Tokyo', 'yyyy-MM-dd HH:mm:ss');
const log = (kind, who, what) => sheet('ログ').appendRow([now(), kind, who, what]);
const adminMail = () => conf()['運営の通知先メール'] || Session.getEffectiveUser().getEmail();
const sender = () => conf()['送信者名'] || '伏線 運営';

// ───────────────────────── 1. 初期設定
function setup() {
  const ss = SS();
  const p = PropertiesService.getScriptProperties();
  if (!p.getProperty('FORM_SHELF')) {
    const f = FormApp.create('伏線｜本棚登録');
    f.setDescription('公式サイトの「本棚」に並べる本を登録します。1〜5冊、一冊ごとにひとこと。運営が確認してから公開します（翌日〜数日）。並べ替え・入れ替えは、同じフォームから送り直してください。古いものと差し替えます。\n公開されるのは：屋号（またはお名前）、お店の名前、地域、自己紹介、本と一言。メールアドレスは公開しません。');
    f.setCollectEmail(false);
    f.addTextItem().setTitle('メールアドレス（お申し込み時と同じもの）').setRequired(true);
    f.addTextItem().setTitle('屋号（棚の名前。なければお名前）').setRequired(true);
    f.addTextItem().setTitle('お店の名前（いま棚を借りているシェア型書店。なければ「なし」）').setRequired(true);
    f.addListItem().setTitle('地域').setChoiceValues(['北海道・東北', '関東', '中部', '近畿', '中国', '四国', '九州・沖縄', '海外']).setRequired(true);
    f.addParagraphTextItem().setTitle('自己紹介（100字くらい。棚の上に貼る紙だと思って）').setRequired(false);
    for (let i = 1; i <= 5; i++) {
      f.addPageBreakItem().setTitle(i + '冊目' + (i === 1 ? '' : '（なければ空欄のまま次へ）'));
      f.addTextItem().setTitle(i + '冊目：タイトル').setRequired(i === 1);
      f.addTextItem().setTitle(i + '冊目：著者').setRequired(false);
      f.addParagraphTextItem().setTitle(i + '冊目：ひとこと（なぜこれが手元にあるのか）').setRequired(false);
    }
    f.addPageBreakItem().setTitle('最後に');
    f.addParagraphTextItem().setTitle('非公開にしたい項目、運営への連絡').setRequired(false);
    f.addCheckboxItem().setTitle('確認').setChoiceValues(['上の内容を公式サイトの本棚に載せてよい']).setRequired(true);
    f.setConfirmationMessage('ありがとうございます。運営が確認してから本棚に並べます。');
    f.setDestination(FormApp.DestinationType.SPREADSHEET, ss.getId());
    p.setProperty('FORM_SHELF', f.getId());
    log('setup', 'form', '本棚登録フォームを作成 ' + f.getPublishedUrl());
  }
  if (!p.getProperty('FORM_LEAVE')) {
    const f = FormApp.create('伏線｜退会・変更の申請');
    f.setDescription('解約そのものは Stripe のお客様ページからいつでもできます（解約した月の末日まで参加でき、翌月から請求が止まります）。ここは「ひとこと残していきたい」「本棚の表示を直してほしい」「棚主になった／離れた」などの連絡窓口です。');
    f.addTextItem().setTitle('メールアドレス（お申し込み時と同じもの）').setRequired(true);
    f.addTextItem().setTitle('屋号またはお名前').setRequired(true);
    f.addMultipleChoiceItem().setTitle('ご用件').setChoiceValues(['退会します（Stripeの解約も済ませた／これからする）', '本棚の内容を直してほしい・消してほしい', '棚主になった／棚を離れた（表示の更新）', '登録メールアドレスの変更', 'その他の相談']).setRequired(true);
    f.addParagraphTextItem().setTitle('内容・ひとこと').setRequired(false);
    f.setConfirmationMessage('受け取りました。運営から折り返します。');
    f.setDestination(FormApp.DestinationType.SPREADSHEET, ss.getId());
    p.setProperty('FORM_LEAVE', f.getId());
    log('setup', 'form', '申請フォームを作成 ' + f.getPublishedUrl());
  }
  // 設定シートにURLを書く
  const s = sheet('設定');
  const urls = [['本棚登録フォームURL', FormApp.openById(p.getProperty('FORM_SHELF')).getPublishedUrl()],
                ['申請フォームURL', FormApp.openById(p.getProperty('FORM_LEAVE')).getPublishedUrl()],
                ['本棚JSON（デプロイ後に表示）', ScriptApp.getService().getUrl() || '（ウェブアプリとしてデプロイすると入ります）']];
  s.getRange(12, 1, urls.length, 2).setValues(urls);
  // シートの見出し
  const sh = sheet('本棚');
  if (sh.getLastRow() === 0) sh.appendRow(['受付日時', '公開', 'メールアドレス', '屋号', 'お店の名前', '地域', '自己紹介', '本（JSON）', '連絡', '確認']);
  const ap = sheet('申請');
  if (ap.getLastRow() === 0) ap.appendRow(['受付日時', 'メールアドレス', '屋号', 'ご用件', '内容', '対応', '対応日']);
  // トリガー
  ScriptApp.getProjectTriggers().forEach(t => ScriptApp.deleteTrigger(t));
  ScriptApp.newTrigger('onFormSubmit').forSpreadsheet(ss).onFormSubmit().create();
  ScriptApp.newTrigger('dailyCheck').timeBased().everyDays(1).atHour(7).create();
  log('setup', 'trigger', 'onFormSubmit / dailyCheck 07:00');
}

// ───────────────────────── 2. フォーム回答
function onFormSubmit(e) {
  const nv = e.namedValues || {};
  const get = (k) => { const key = Object.keys(nv).find(x => x.indexOf(k) === 0); return key ? String((nv[key] || [''])[0]).trim() : ''; };
  if (get('ご用件')) {
    sheet('申請').appendRow([now(), get('メールアドレス'), get('屋号またはお名前'), get('ご用件'), get('内容'), '', '']);
    MailApp.sendEmail({ to: adminMail(), name: sender(), subject: '【伏線】申請：' + get('ご用件') + '／' + get('屋号またはお名前'),
      body: '申請フォームに回答がありました。\n\n屋号：' + get('屋号またはお名前') + '\nメール：' + get('メールアドレス') + '\nご用件：' + get('ご用件') + '\n内容：\n' + get('内容') + '\n\nスプレッドシート「申請」シートで対応を記録してください。\n' + SS().getUrl() });
    log('申請', get('メールアドレス'), get('ご用件'));
    return;
  }
  if (get('屋号（棚の名前')) {
    const books = [];
    for (let i = 1; i <= 5; i++) {
      const t = get(i + '冊目：タイトル'); if (!t) continue;
      books.push({ title: t, author: get(i + '冊目：著者'), note: get(i + '冊目：ひとこと') });
    }
    const mail = get('メールアドレス');
    const sh = sheet('本棚');
    // 同じメールの古い行は「公開」を外す（差し替え）
    const vals = sh.getDataRange().getValues();
    for (let r = 1; r < vals.length; r++) if (String(vals[r][2]).toLowerCase() === mail.toLowerCase() && vals[r][1] === true) sh.getRange(r + 1, 2).setValue(false);
    sh.appendRow([now(), false, mail, get('屋号（棚の名前'), get('お店の名前'), get('地域'), get('自己紹介'), JSON.stringify(books), get('非公開にしたい項目'), get('確認')]);
    const row = sh.getLastRow();
    sh.getRange(row, 2).insertCheckboxes();
    MailApp.sendEmail({ to: adminMail(), name: sender(), subject: '【伏線】本棚の登録：' + get('屋号（棚の名前') + '（' + books.length + '冊）',
      body: '本棚登録フォームに回答がありました。内容を見て、「本棚」シートの「公開」にチェックを入れると公式サイトに並びます。\n\n屋号：' + get('屋号（棚の名前') + '\nお店：' + get('お店の名前') + '\n地域：' + get('地域') + '\n自己紹介：' + get('自己紹介') + '\n\n' + books.map((b, i) => (i + 1) + '. ' + b.title + (b.author ? '／' + b.author : '') + '\n   ' + b.note).join('\n') + '\n\n連絡欄：' + get('非公開にしたい項目') + '\n\n' + SS().getUrl() });
    log('本棚', mail, books.length + '冊');
  }
}

// ───────────────────────── 3. 本棚JSON
function doGet(e) {
  const key = PropertiesService.getScriptProperties().getProperty('API_KEY') || '';
  if (key && (!e || !e.parameter || e.parameter.key !== key)) return json({ error: 'key' });
  const cache = CacheService.getScriptCache();
  const hit = cache.get('shelves');
  if (hit) return ContentService.createTextOutput(hit).setMimeType(ContentService.MimeType.JSON);
  const vals = sheet('本棚').getDataRange().getValues();
  const shelves = [];
  for (let r = 1; r < vals.length; r++) {
    const v = vals[r]; if (v[1] !== true) continue;
    let books = []; try { books = JSON.parse(v[7] || '[]'); } catch (err) {}
    shelves.push({ id: 's' + r, owner: v[3], shop: (v[4] && v[4] !== 'なし') ? v[4] : '', area: v[5], intro: v[6], books });
  }
  const out = JSON.stringify({ shelves, updated: now() });
  cache.put('shelves', out, 300);
  return ContentService.createTextOutput(out).setMimeType(ContentService.MimeType.JSON);
}
const json = (o) => ContentService.createTextOutput(JSON.stringify(o)).setMimeType(ContentService.MimeType.JSON);

// ───────────────────────── 4. Stripe webhook
function doPost(e) {
  const secret = PropertiesService.getScriptProperties().getProperty('STRIPE_WEBHOOK_SECRET') || '';
  const raw = e.postData && e.postData.contents || '';
  // 署名の確認。GAS は生ヘッダーが読めないので、Stripe 側の webhook URL に ?k=（秘密の合言葉）を付けて照合する
  const k = PropertiesService.getScriptProperties().getProperty('WEBHOOK_KEY') || '';
  if (k && (!e.parameter || e.parameter.k !== k)) return json({ ok: false, error: 'key' });
  let ev; try { ev = JSON.parse(raw); } catch (err) { return json({ ok: false }); }
  try {
    if (ev.type === 'checkout.session.completed') onCheckout(ev.data.object);
    else if (ev.type === 'customer.subscription.deleted') onCancel(ev.data.object);
    else log('stripe', ev.type, '（処理なし）');
  } catch (err) { log('error', ev.type, String(err)); }
  return json({ ok: true });
}

function onCheckout(s) {
  const email = (s.customer_details && s.customer_details.email) || s.customer_email || '';
  const name = (s.customer_details && s.customer_details.name) || '';
  const cf = {}; (s.custom_fields || []).forEach(f => { cf[f.key] = (f.text && f.text.value) || (f.dropdown && f.dropdown.value) || ''; });
  const keys = Object.keys(cf);
  const yago = cf[keys[0]] || ''; const shop = cf[keys[1]] || '';
  const disc = s.total_details && s.total_details.amount_discount ? s.total_details.amount_discount : 0;
  const ns = sheet('名簿');
  const id = 'F' + Utilities.formatDate(new Date(), 'Asia/Tokyo', 'yyMMdd') + '-' + String(ns.getLastRow()).padStart(3, '0');
  ns.appendRow([id, now(), '在籍', name, email, yago, shop, '', disc > 0 ? '棚主割' : '', s.amount_total || '', s.customer || '', s.subscription || '', '', '', '', '']);
  const row = ns.getLastRow();
  sendWelcome(email, name, yago);
  ns.getRange(row, 13).setValue(now());
  log('入会', email, yago + '／' + shop + (disc > 0 ? '／棚主割' : ''));
}

function sendWelcome(email, name, yago) {
  const c = conf();
  const body = (name ? name + ' さん' : yago + ' さん') + '\n\n「伏線」へのお申し込み、ありがとうございます。線が一本、引かれました。\n\n' +
    '────────────────\n① メンバーサイト\n────────────────\n' + (c['メンバーサイトURL'] || '') + '\n合言葉：' + (c['合言葉（案内メールに載せる）'] || '') + '（半角英字）\n「はじめに」を3分だけ読んでください。\n\n' +
    '────────────────\n② Slack に入る\n────────────────\n' + (c['Slack招待リンク'] || '（準備中。メンバーサイトの中のリンクからどうぞ）') + '\n「#はじめまして」に、屋号・お店・好きな本を一冊。\n\n' +
    '────────────────\n③ 本棚をつくる\n────────────────\nメンバーサイトの「本棚」から、好きな本を1〜5冊。運営が確認してから公式サイトに並びます。\n\n' +
    '解約・カードの変更はいつでも、お客様ページ（Stripe）から。\n\n合言葉とSlackの招待は、参加者以外に渡さないでください。\n何か分からないことがあれば、このメールに返信してください。\n\n' + (c['サービス名'] || '伏線') + '\n運営 合同会社拵える';
  MailApp.sendEmail({ to: email, name: sender(), replyTo: adminMail(), subject: '【伏線】ようこそ。メンバーサイトの合言葉とSlackのご案内', body });
}

function onCancel(sub) {
  const ns = sheet('名簿');
  const vals = ns.getDataRange().getValues();
  let hit = -1;
  for (let r = 1; r < vals.length; r++) if (String(vals[r][11]) === String(sub.id) || String(vals[r][10]) === String(sub.customer)) hit = r;
  if (hit >= 0) { ns.getRange(hit + 1, 3).setValue('退会'); ns.getRange(hit + 1, 15).setValue(now()); }
  const who = hit >= 0 ? vals[hit][4] + '（' + vals[hit][5] + '）' : sub.customer;
  MailApp.sendEmail({ to: adminMail(), name: sender(), subject: '【伏線】退会：' + who,
    body: 'Stripe のサブスクリプションが終了しました。\n\n' + who + '\n\n手でお願いしたいこと：\n・Slack からこの方を外す（無料プランなので手作業）\n・本棚を残すか本人に確認（既定では残します）\n\n' + SS().getUrl() });
  log('退会', who, sub.id);
}

// ───────────────────────── 5. 毎朝
function dailyCheck() {
  const vals = sheet('名簿').getDataRange().getValues();
  const stale = [];
  const t3 = Date.now() - 3 * 86400000;
  for (let r = 1; r < vals.length; r++) {
    const v = vals[r]; if (v[2] !== '在籍') continue;
    const joined = new Date(v[1]).getTime();
    if (!v[12]) stale.push('案内メール未送信：' + v[4] + '（' + v[5] + '）');
    else if (!v[13] && joined < t3) stale.push('Slack未参加3日以上：' + v[4] + '（' + v[5] + '）');
  }
  const pending = sheet('本棚').getDataRange().getValues().filter((v, i) => i > 0 && v[1] !== true && v[9]).length;
  if (!stale.length && !pending) return;
  MailApp.sendEmail({ to: adminMail(), name: sender(), subject: '【伏線】けさの確認（' + (stale.length + (pending ? 1 : 0)) + '件）',
    body: (stale.length ? stale.join('\n') + '\n\n' : '') + (pending ? '本棚の公開待ち：' + pending + '件（「本棚」シートの公開にチェック）\n\n' : '') + SS().getUrl() });
}
