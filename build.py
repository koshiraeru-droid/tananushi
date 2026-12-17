# -*- coding: utf-8 -*-
"""ちいさな本屋さん（TINY BOOKSHOPS）のサイトを書き出す。HTMLは直接編集せず、ここを直して python3 build.py"""
import html as _h, os
HERE = os.path.dirname(os.path.abspath(__file__))

SITE = {
    "name": "ちいさな本屋さん",
    "en": "TINY BOOKSHOPS",
    "tag": "全国の棚主がつながる、オンラインの本棚",
    "url": "",                       # 独自ドメインが決まったら https://...
    "noindex": True,                 # 公開時に False
    # 連絡先メール。環境変数 TANANUSHI_MAIL で渡す（スクリプトには書かない）
    "mail": os.environ.get("TANANUSHI_MAIL", ""),
}
# 決済と招待のリンク（Stripe Payment Link と Slack の招待リンクが出来たら差し替え）
LINK = {
    "pay_500": "https://buy.stripe.com/4gMaEQ2x3crKfhDdWOe7m00",   # 棚主 月500円
    "pay_980": "https://buy.stripe.com/4gMdR22x3ezS1qNf0Se7m01",   # オンラインのみ 月980円
    "slack":   "#slack",     # Slack 共有招待リンク
    "zoom":    "https://us06web.zoom.us/j/83731245135?pwd=ztk3qmXNBbWZqVmvcvSr465WUkEOfT.1",      # いつでも使える Zoom の部屋
    "portal":  "https://billing.stripe.com/p/login/4gMaEQ2x3crKfhDdWOe7m00",    # Stripe カスタマーポータル（解約・カード変更）
}
PRICE = {"tenant": 500, "online": 980}

# 棚（ヒーロー）。name/sub を入れた箱は埋まり、"" は空き箱。参加した人が増えるたびに足す
SHELF = [
    ("工夫舎ブックアパートメント", "山口・宇部"),
] + [("", "")] * 17

SHELF_JS = '''<script>
(function(){var w=document.querySelector('.shelf-wall');if(!w)return;
function fill(){w.querySelectorAll('.box.pad').forEach(function(x){x.remove()});
 var cols=getComputedStyle(w).gridTemplateColumns.split(' ').length,n=w.children.length,r=n%cols;
 for(var i=0;r&&i<cols-r;i++){var d=document.createElement('div');d.className='box empty pad';d.innerHTML='<div class="n">空き</div>';w.appendChild(d)}}
fill();addEventListener('resize',fill);
 // 棚に箱を置いていく（読み込み時に一度だけ）
 var boxes=w.querySelectorAll('.box');
 boxes.forEach(function(b,i){b.style.transitionDelay=(Math.min(i,40)*45)+'ms'});
 requestAnimationFrame(function(){requestAnimationFrame(function(){w.classList.add('in')})});
})();
// スクロールで現れる
(function(){var els=document.querySelectorAll('.rv,.rv-stagger');
 if(!('IntersectionObserver' in window)){els.forEach(function(x){x.classList.add('in')});return}
 var io=new IntersectionObserver(function(es){es.forEach(function(en){if(en.isIntersecting){en.target.classList.add('in');io.unobserve(en.target)}})},{rootMargin:'0px 0px -8% 0px',threshold:.08});
 els.forEach(function(x){io.observe(x)})})();
</script>'''

def e(s): return _h.escape(s, quote=True)

def pic(name, alt, sizes="(max-width:760px) 100vw, 50vw", cls=""):
    return (f'<figure class="pic {cls}"><img src="img/{name}-md.jpg" '
            f'srcset="img/{name}-md.jpg 1000w, img/{name}-lg.jpg 1800w" sizes="{sizes}" '
            f'alt="{e(alt)}" loading="lazy" decoding="async"></figure>')

def contact():
    m = SITE["mail"]
    return f'<a href="mailto:{e(m)}">お問合わせ</a>' if m else '<a href="legal.html">お問合わせ</a>'

def head(title, desc, page):
    robots = '<meta name="robots" content="noindex, nofollow">\n' if SITE["noindex"] else ""
    return f"""<!doctype html>
<html lang="ja">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{e(title)}</title>
<meta name="description" content="{e(desc)}">
<meta name="claude:search" content="シェア型書店の棚主が全国でつながるオンラインコミュニティの案内ページ。参加の区分と月額、できること、参加の流れ、よくある質問が読める。青い壁に本棚の箱が並ぶデザイン。">
{robots}<link rel="icon" href="favicon.svg" type="image/svg+xml">
<link rel="preconnect" href="https://fonts.googleapis.com">
<link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link href="https://fonts.googleapis.com/css2?family=Shippori+Mincho+B1:wght@500;600;700&family=Zen+Kaku+Gothic+New:wght@400;500;700&display=swap" rel="stylesheet">
<link rel="stylesheet" href="style.css">
</head>
<body class="p-{page}">
<header class="hd"><div class="wide">
<a class="brand" href="index.html">{e(SITE['name'])}<small>{e(SITE['en'])}</small></a>
<nav class="nav">
<a href="index.html#about">これは何か</a>
<a href="index.html#what">できること</a>
<a href="index.html#who">料金</a>
<a href="index.html#faq">よくある質問</a>
<a href="index.html#join">参加する</a>
</nav>
</div></header>
"""

def foot():
    return f"""<footer class="ft"><div class="wide">
<span>運営　合同会社拵える（シェア型書店 工夫舎ブックアパートメント）</span>
<span><a href="legal.html">特定商取引法に基づく表記・規約</a>　{contact()}</span>
</div></footer>
</body>
</html>
"""

def shelf():
    out = []
    for n, s in SHELF:
        if n:
            out.append(f'<div class="box"><div class="n">{e(n)}</div><div class="s">{e(s)}</div></div>')
        else:
            out.append('<div class="box empty"><div class="n">空き</div></div>')
    out.append('<div class="box you"><div class="n">あなたの箱</div><div class="s">申込むと、ここに並びます</div></div>')
    return "".join(out)

def page_index():
    t, o = PRICE["tenant"], PRICE["online"]
    return head(f"{SITE['name']}｜{SITE['tag']}",
                "シェア型書店の棚主どうしが、地域をこえてつながるオンラインの本棚。いま棚を借りている人も、以前借りていた人も。", "home") + f"""
<section class="hero" id="top">
<div class="wide">
<h1>棚は、<br class="sp">お店をこえてつながる。</h1>
<p class="lead">シェア型書店に一箱の棚を借りている人、借りていた人、これから借りたい人。<br>
その一人ひとりが、地域をこえて同じ本棚に並ぶ場所です。</p>
<div class="cta-row">
<a class="btn solid" href="{e(LINK['pay_500'])}"><b>棚主として参加する</b><span>いま、どこかの棚を借りている方　月{t:,}円</span></a>
<a class="btn" href="{e(LINK['pay_980'])}"><b>オンラインで参加する</b><span>以前借りていた方・これからの方　月{o:,}円</span></a>
</div>
<p class="hero-note">入会金なし。いつでもやめられます。</p>
</div>
<div class="shelf">
<div class="shelf-wall">{shelf()}</div>
<p class="shelf-cap">この棚は、参加した人の数だけ増えていきます</p>
</div>
</section>
{SHELF_JS}

<section id="about"><div class="wide split">
{pic("shelf-window", "窓辺の本棚に並ぶ本", "(max-width:760px) 100vw, 42vw", "rv")}
<div class="prose">
<h2 class="sec-h rv"><small>これは何か</small>棚を借りた人だけが入れる、ひとつの本棚</h2>
<p>シェア型書店は、全国にどんどん増えています。ひとつのお店に、本を選んで並べる人が何十人もいる。でもそのつながりは、お店の中で閉じていて、隣の県のシェア型書店に誰がいるのかは分かりません。</p>
<p>棚を手放したあとは、もっと見えなくなります。本を選んで人に手渡す面白さを知ってしまった人が、ただの「元・棚主」になって散らばっていく。</p>
<p>棚をひとつ借りて、本を選んで、誰かに手渡している。それはもう、ちいさな本屋さんです。{e(SITE['name'])}は、その人たちを<strong>ひとつの本棚に並べなおす</strong>場所です。いまどこかの棚を借りている人は安く、棚はないけれど続けたい人も入れる。一度でもどこかのシェア型書店と関わった人は、ずっとここにいられます。</p>
<p>やることは決めていません。本の話をする、ZINEをつくる、詩や短歌を書く、noteを書く、それを一緒にやる。棚主がそれぞれの箱でやってきたことを、ここでは一緒にやれます。</p>
</div>
</div></section>

<div class="band">{pic("book-table", "テーブルに置かれた一冊の本とコーヒー", "100vw", "rv band-pic")}
<p class="band-cap rv">本を選んで、人に手渡す。その面白さを知ってしまった人たちの場所です。</p></div>

<section id="what"><div class="inner">
<h2 class="sec-h rv"><small>できること</small>参加すると、こうなります</h2>
<ul class="list rv-stagger">
<li><h3>Slackで、全国の棚主と話せる</h3><p>本のこと、棚のこと、つくっているもののこと。地域ごと・テーマごとの部屋で、いつでも。</p></li>
<li><h3>月に一度、オンラインの定例会</h3><p>顔を見て話す時間。遠くの棚主が、何を選んでどう並べているかを聞けます。</p></li>
<li><h3>いつでも使えるZoomの部屋</h3><p>参加者ならだれでも開ける部屋をひとつ置いておきます。読書会でも、つくる会でも、勝手に集まってください。</p></li>
<li><h3>あなたの箱が、この棚に並ぶ</h3><p>屋号と、いま借りているお店（または借りていたお店）、おすすめの本。全国の棚主の一覧に載ります。</p></li>
<li><h3>本のイベントへの出店案内</h3><p>文藝市庭（山口・宇部）をはじめ、各地のブックイベントの出店枠を、参加者に先に案内します。</p></li>
<li><h3>一緒につくる</h3><p>ZINE、詩集、短歌、エッセイ。ひとりで箱に並べてきたものを、ここでは一緒につくれます。</p></li>
</ul>
</div></section>

<section id="who"><div class="inner mid">
<h2 class="sec-h rv"><small>料金</small>いま棚があるかどうかで、ふたつ</h2>
<div class="who rv-stagger">
<div>
<h3>いま、棚を借りている</h3>
<p class="price">{t:,}円<small>／月</small></p>
<p>全国のどのシェア型書店でも。申込のときに、お店の名前を教えてください。</p>
<a class="btn solid" href="{e(LINK['pay_500'])}"><b>棚主として参加する</b></a>
</div>
<div>
<h3>以前、借りていた</h3>
<p class="price">{o:,}円<small>／月</small></p>
<p>棚は手放したけれど、本を選んで手渡すことは続けたい方。</p>
<a class="btn" href="{e(LINK['pay_980'])}"><b>オンラインで参加する</b></a>
</div>
<div>
<h3>これから、借りたい</h3>
<p class="price">{o:,}円<small>／月</small></p>
<p>まだ棚はないけれど、棚主たちの中に入ってみたい方。どこの店が空いているかも分かります。</p>
<a class="btn" href="{e(LINK['pay_980'])}"><b>オンラインで参加する</b></a>
</div>
</div>
<ul class="notes">
<li>入会金はありません。月額のみ、クレジットカードでのお支払いです。</li>
<li>解約はいつでもできます。解約した月の末日まで参加でき、日割りの返金はありません。</li>
<li>棚を手放したときは、{o:,}円の区分に切り替えてそのまま続けられます。</li>
</ul>
</div></section>

<section id="join"><div class="wide split split-r">
<div>
<h2 class="sec-h rv"><small>参加の流れ</small>5分で、棚に並びます</h2>
<ol class="steps rv-stagger">
<li><h3>区分を選んで、申込む</h3><p>上のボタンから。名前・メールアドレス・屋号・お店の名前を入力して、カードを登録します。</p></li>
<li><h3>届いたメールから、Slackに入る</h3><p>お支払いの完了画面とメールに、Slackの招待リンクがあります。</p></li>
<li><h3>自己紹介の部屋に、ひとこと</h3><p>屋号と、いま（または以前）のお店と、好きな本を一冊。それで、あなたの箱がこの棚に並びます。</p></li>
</ol>
</div>
{pic("cabinet", "本と小物が並ぶ木の棚", "(max-width:760px) 100vw, 42vw", "rv")}
</div></section>

<section id="faq"><div class="inner">
<h2 class="sec-h rv">よくある質問</h2>
<details><summary>「シェア型書店」に決まった定義はありますか</summary><p>ここでは、ひとつのお店の棚を区切って、複数の人がそれぞれ本を選んで売っている形の本屋をそう呼んでいます。「一箱本屋」「棚貸し本屋」「共同書店」など呼び方はさまざまで、どれでも構いません。</p></details>
<details><summary>棚を借りていることは、どうやって確認しますか</summary><p>申込のときに書いてもらったお店の名前を見るだけで、証明は求めません。信じています。</p></details>
<details><summary>お店の側（オーナー）も参加できますか</summary><p>できます。棚主としての区分でご参加ください。お店の空き棚や募集の案内も、ここで出せます。</p></details>
<details><summary>Slackを使ったことがありません</summary><p>招待リンクを開くと、名前とパスワードを決めるだけで入れます。スマホのアプリもあります。はじめの設定は、自己紹介の部屋で聞いてください。</p></details>
<details><summary>やめたいときは</summary><p>登録したメールアドレスで、お客様ページからいつでも解約できます。その月の末日まで参加でき、翌月から請求が止まります。</p></details>
<details><summary>海外からも参加できますか</summary><p>できます。いまは日本語だけですが、いずれ。</p></details>
</div></section>

<section class="close"><div class="inner rv">
<h2>あなたの箱を、この棚に。</h2>
<p>どこの店の棚主でも、元・棚主でも。本を選んで人に手渡してきた人なら、もう仲間です。</p>
<div class="cta-row">
<a class="btn solid" href="{e(LINK['pay_500'])}"><b>棚主として参加する</b><span>月{t:,}円</span></a>
<a class="btn" href="{e(LINK['pay_980'])}"><b>オンラインで参加する</b><span>月{o:,}円</span></a>
</div>
</div></section>
""" + foot()

def page_welcome():
    return head(f"ようこそ｜{SITE['name']}", "参加ありがとうございます。Slackへの入り方。", "welcome") + f"""
<section class="page"><div class="inner prose">
<h1>ようこそ、棚へ。</h1>
<p>お支払いが完了しました。あとはSlackに入るだけです。同じ内容をメールでもお送りしています。</p>
<h2>1. Slackに入る</h2>
<div class="kv"><a class="big" href="{e(LINK['slack'])}">Slackの招待リンクを開く</a>
<p style="margin:10px 0 0;font-size:13.5px;color:var(--muted)">名前は屋号でも本名でも。あとから変えられます。</p></div>
<h2>2. 自己紹介の部屋に、ひとこと</h2>
<p>「#自己紹介」に、屋号・いま（または以前）のお店・好きな本を一冊。それであなたの箱がこの棚に並びます。</p>
<h2>3. Zoomの部屋</h2>
<div class="kv"><a class="big" href="{e(LINK['zoom'])}">いつでも使えるZoomの部屋</a>
<p style="margin:10px 0 0;font-size:13.5px;color:var(--muted)">参加者ならだれでも、いつでも開けます。使うときはSlackでひとこと声をかけてください。</p></div>
<h2>解約・カードの変更</h2>
<p>お客様ページから、いつでも。登録したメールアドレスを入力すると、ログイン用のリンクが届きます。<br><a href="{e(LINK['portal'])}" style="border-bottom:1px solid currentColor">お客様ページを開く</a></p>
</div></section>
""" + foot()

def page_legal():
    t, o = PRICE["tenant"], PRICE["online"]
    mail = e(SITE["mail"]) if SITE["mail"] else "（公開前に記入）"
    return head(f"特定商取引法に基づく表記・規約｜{SITE['name']}", "運営者情報、料金、支払い方法、解約について。", "legal") + f"""
<section class="page"><div class="inner">
<h1>特定商取引法に基づく表記</h1>
<dl>
<dt>販売事業者</dt><dd>合同会社拵える</dd>
<dt>代表者</dt><dd>根来正樹</dd>
<dt>所在地</dt><dd>〒755-0032 山口県宇部市寿町二丁目6-13（工夫舎）</dd>
<dt>電話番号</dt><dd>090-8361-7384（お問合わせはメールでお願いします）</dd>
<dt>メールアドレス</dt><dd>{mail}</dd>
<dt>サービス名</dt><dd>{e(SITE['name'])}（オンラインコミュニティ）</dd>
<dt>料金</dt><dd>棚主 月額{t:,}円／オンライン参加 月額{o:,}円（いずれも税込）。入会金なし。</dd>
<dt>料金以外の費用</dt><dd>インターネット接続にかかる通信費はお客様のご負担です。</dd>
<dt>支払い方法</dt><dd>クレジットカード（Stripe）。申込時に初回分を決済し、以後毎月同じ日に自動で決済されます。</dd>
<dt>提供時期</dt><dd>決済完了後すぐに、Slackの招待リンクをご案内します。</dd>
<dt>解約</dt><dd>お客様ページからいつでも解約できます。解約した月の末日まで利用でき、翌月以降の請求は発生しません。</dd>
<dt>返金</dt><dd>サービスの性質上、お支払い済みの料金の返金はいたしません（日割りもありません）。</dd>
</dl>

<h2>参加にあたってのお約束</h2>
<p style="font-size:14.5px;color:var(--muted)">
・Slack上の投稿は参加者のものです。無断で外に持ち出さないでください。<br>
・本と人を大切にする場所です。営業目的だけの投稿、他の参加者への迷惑行為があった場合は、参加をお断りすることがあります。<br>
・区分（棚主／オンライン参加）は自己申告です。棚を手放したときは、オンライン参加に切り替えてください。</p>

<h2>個人情報について</h2>
<p style="font-size:14.5px;color:var(--muted)">
お預かりした氏名・メールアドレス・屋号・お店の名前は、このサービスの運営（決済、Slackへの招待、ご連絡、棚主一覧への掲載）にのみ使います。決済情報はStripe社が保管し、当社はカード番号を保持しません。掲載を望まない項目があれば、メールでお知らせください。</p>
</div></section>
""" + foot()

for fn, fx in [("index.html", page_index), ("welcome.html", page_welcome), ("legal.html", page_legal)]:
    with open(os.path.join(HERE, fn), "w", encoding="utf-8") as f:
        f.write(fx())
    print("wrote", fn)
