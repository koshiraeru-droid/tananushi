// 伏線 メンバーサイト（/members）の合言葉チェック（Vercel Edge Middleware）
// 合言葉はリポジトリに置かない。Vercel の環境変数 FUKUSEN_PASS_HASH に、
//   python3 -c "import hashlib;print(hashlib.sha256(b'fukusen-members-v1:合言葉').hexdigest())"
// の値を入れる。変えると、ログイン済みの人も入り直しになる。

export const config = { matcher: ['/members', '/members/:path*'] };

const SALT = 'fukusen-members-v1';
const PASS_HASH = (typeof process !== 'undefined' && process.env && process.env.FUKUSEN_PASS_HASH) || '';
const COOKIE = 'fukusen_member';
const MAX_AGE = 60 * 60 * 24 * 400;

async function sha256(text) {
  const buf = await crypto.subtle.digest('SHA-256', new TextEncoder().encode(text));
  return [...new Uint8Array(buf)].map((b) => b.toString(16).padStart(2, '0')).join('');
}
// クッキーには合言葉そのものではなく、ハッシュからさらに作った値を入れる
const token = () => sha256(PASS_HASH + ':session');
const next = () => new Response(null, { headers: { 'x-middleware-next': '1' } });

function loginPage(error) {
  const html = `<!DOCTYPE html><html lang="ja"><head><meta charset="UTF-8"><meta name="viewport" content="width=device-width, initial-scale=1">
<meta name="robots" content="noindex,nofollow"><title>メンバーサイト｜伏線</title><link rel="icon" href="/favicon.svg" type="image/svg+xml">
<link href="https://fonts.googleapis.com/css2?family=Shippori+Mincho+B1:wght@400;500&family=Zen+Kaku+Gothic+New:wght@400;500&family=Cormorant+Garamond:ital,wght@1,500&display=swap" rel="stylesheet">
<style>
*{box-sizing:border-box;margin:0}
body{min-height:100svh;display:flex;align-items:center;justify-content:center;padding:24px;font-family:"Zen Kaku Gothic New",sans-serif;color:#1c2a58;background:#f4efe4;position:relative;overflow:hidden}
svg.th{position:absolute;left:0;right:0;top:50%;width:100%;height:120px;transform:translateY(-10px);pointer-events:none}
svg.th path{fill:none;stroke:#d9641e;stroke-width:1.6;stroke-linecap:round}
.box{position:relative;width:min(380px,100%);text-align:center;background:#f4efe4;padding:28px 10px}
.kind{font-size:12px;letter-spacing:.3em;margin-bottom:6px}
h1{font-family:"Shippori Mincho B1",serif;font-weight:500;font-size:46px;letter-spacing:.3em;margin-right:-.3em;line-height:1}
.en{font-family:"Cormorant Garamond",serif;font-style:italic;font-size:15px;letter-spacing:.08em;opacity:.7;margin:8px 0 30px}
input{width:100%;padding:13px 16px;border:1.5px solid #1c2a58;border-radius:0;background:transparent;color:#1c2a58;font:inherit;font-size:16px;text-align:center;letter-spacing:.14em;outline:none}
input:focus{border-color:#d9641e}
button{margin-top:12px;width:100%;padding:13px;border:0;background:#1c2a58;color:#f4efe4;font:inherit;font-size:14px;letter-spacing:.3em;cursor:pointer}
.err{margin-top:16px;font-size:13px;color:#b5401a}
.note{margin-top:26px;font-size:12px;line-height:1.9;opacity:.75}
.note a{color:inherit}
</style></head><body>
<svg class="th" viewBox="0 0 1200 120" preserveAspectRatio="none" aria-hidden="true"><path d="M0 60 C120 56 160 70 260 64 C360 58 400 50 520 58 C640 66 700 72 820 60 C940 48 1000 70 1200 62"/></svg>
<form class="box" method="post" action="/members/login">
<p class="kind">オンラインシェア型書店</p><h1>伏線</h1><p class="en">members</p>
<input type="password" name="password" placeholder="合言葉" autocomplete="current-password" required autofocus>
<button type="submit">ひらく</button>
${error ? '<p class="err">合言葉がちがうようです。半角英字で、もう一度。</p>' : ''}
<p class="note">合言葉は、お申し込み後にお送りするメールに書いてあります。<br>分からなくなったら <a href="/legal">お問合わせ</a> へ。</p>
</form></body></html>`;
  return new Response(html, { status: error ? 401 : 200, headers: { 'content-type': 'text/html; charset=utf-8', 'x-robots-tag': 'noindex, nofollow', 'cache-control': 'no-store' } });
}

export default async function middleware(request) {
  const url = new URL(request.url);

  if (url.pathname === '/members/login' && request.method === 'POST') {
    const form = await request.formData();
    const pw = String(form.get('password') || '').trim().toLowerCase();
    if (PASS_HASH && (await sha256(SALT + ':' + pw)) === PASS_HASH) {
      return new Response(null, {
        status: 303,
        headers: {
          location: '/members',
          'set-cookie': `${COOKIE}=${await token()}; Path=/members; Max-Age=${MAX_AGE}; HttpOnly; Secure; SameSite=Lax`,
          'cache-control': 'no-store',
        },
      });
    }
    return loginPage(true);
  }

  if (url.pathname === '/members/logout') {
    return new Response(null, { status: 303, headers: { location: '/', 'set-cookie': `${COOKIE}=; Path=/members; Max-Age=0; HttpOnly; Secure; SameSite=Lax` } });
  }

  const cookie = request.headers.get('cookie') || '';
  const m = cookie.match(new RegExp('(?:^|;\\s*)' + COOKIE + '=([a-f0-9]+)'));
  const ok = m && m[1] === (await token());
  if (!ok) return loginPage(false);

  // Slack招待・Zoomの部屋。URLは環境変数にだけ置く（リポジトリは公開なので）
  if (url.pathname === '/members/go/slack' || url.pathname === '/members/go/zoom') {
    const env = (typeof process !== 'undefined' && process.env) || {};
    const to = url.pathname.endsWith('slack') ? env.FUKUSEN_SLACK : env.FUKUSEN_ZOOM;
    if (to) return new Response(null, { status: 302, headers: { location: to, 'cache-control': 'no-store' } });
    return new Response('<!doctype html><meta charset="utf-8"><p style="font-family:sans-serif;padding:40px">準備中です。Slackの「#お知らせ」か運営までご連絡ください。</p>', { status: 503, headers: { 'content-type': 'text/html; charset=utf-8', 'cache-control': 'no-store' } });
  }
  return next();
}
