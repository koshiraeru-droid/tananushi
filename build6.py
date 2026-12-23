# -*- coding: utf-8 -*-
"""オンラインシェア型書店 伏線 v6。python3 -I build6.py → index.html / welcome.html / legal.html / members/index.html
HTMLは直接編集せず、ここを直して書き出す。名前・リンク・料金・合言葉の案内はこのファイルの上のほうにまとめてある。"""
import os, json, html as _h, collections
HERE = os.path.dirname(os.path.abspath(__file__))
e = lambda s: _h.escape(str(s), quote=True)

SITE = {
    "name": "伏線",
    "kind": "オンラインシェア型書店",
    "en": "FUKUSEN — online share-type bookshop",
    "tag": "まだ知らない物語が、ここで重なる",
    "url": "",            # 独自ドメインが決まったら https://fukusen-books.jp など
    "noindex": True,      # 公開時に False
    "mail": os.environ.get("TANANUSHI_MAIL", ""),
}
LINK = {
    "pay":    "https://buy.stripe.com/4gMdR22x3ezS1qNf0Se7m01",   # 決済リンク（Stripeを500円に更新したら差し替え）
    # Slack招待・ZoomのURLはリポジトリに置かない。middleware が環境変数 FUKUSEN_SLACK / FUKUSEN_ZOOM へ転送する
    "slack":  "/members/go/slack",
    "zoom":   "/members/go/zoom",
    "portal": "https://billing.stripe.com/p/login/4gMaEQ2x3crKfhDdWOe7m00",
    "list":   "https://note.com/bookresearch/n/n41d6c3b828cc",
}
PRICE = {"base": 500, "off": 500}   # 月500円。工夫舎ブックアパートメントの棚主は無料（棚代に含む）
CODE = ""                     # 2026-12-23 プロモーションコード制は廃止（500円一本）
PASSWORD_HINT = "お申し込み後にお送りするメールに書いてあります。"

SHOPS = json.load(open(os.path.join(HERE, "data", "shops.json"), encoding="utf-8"))
MEMBERS = json.load(open(os.path.join(HERE, "data", "members.json"), encoding="utf-8"))
NOTES = json.load(open(os.path.join(HERE, "data", "notes.json"), encoding="utf-8"))
SHELVES = json.load(open(os.path.join(HERE, "data", "shelves.json"), encoding="utf-8"))
SHELF_API = ""        # 本棚データのJSON（Apps Script のウェブアプリURL）。空ならdata/shelves.jsonだけ
FORM_SHELF = "#form-shelf"   # 本棚登録フォーム（Google フォーム）のURL
FORM_LEAVE = "#form-leave"   # 休会・退会・変更の申請フォーム
MEMBER_SHOPS = {m["shop"] for m in MEMBERS if m.get("shop")}

REGIONS = [
    ("北海道・東北", ["北海道", "青森県", "岩手県", "宮城県", "秋田県", "山形県", "福島県"]),
    ("関東", ["茨城県", "栃木県", "群馬県", "埼玉県", "千葉県", "東京都", "神奈川県"]),
    ("中部", ["新潟県", "富山県", "石川県", "福井県", "山梨県", "長野県", "岐阜県", "静岡県", "愛知県"]),
    ("近畿", ["三重県", "滋賀県", "京都府", "大阪府", "兵庫県", "奈良県", "和歌山県"]),
    ("中国", ["鳥取県", "島根県", "岡山県", "広島県", "山口県"]),
    ("四国", ["徳島県", "香川県", "愛媛県", "高知県"]),
    ("九州・沖縄", ["福岡県", "佐賀県", "長崎県", "熊本県", "大分県", "宮崎県", "鹿児島県", "沖縄県"]),
]
def short_pref(p): return p.replace("県", "").replace("府", "").replace("都", "") if p != "北海道" else p

FONTS = "https://fonts.googleapis.com/css2?family=Shippori+Mincho+B1:wght@400;500;700&family=Zen+Kaku+Gothic+New:wght@400;500;700&family=Cormorant+Garamond:ital,wght@0,500;1,500&display=swap"

# 紙の目：SVGノイズを data URI で背景に敷く
PAPER = ("data:image/svg+xml;utf8," +
    "<svg xmlns='http://www.w3.org/2000/svg' width='220' height='220'><filter id='n'><feTurbulence type='fractalNoise' baseFrequency='.75' numOctaves='3' stitchTiles='stitch'/><feColorMatrix values='0 0 0 0 .25 0 0 0 0 .22 0 0 0 0 .18 0 0 0 .13 0'/></filter><rect width='220' height='220' filter='url(%23n)'/></svg>")

# 紙の下を走る線。少し手の揺れを入れた一本の線。幅1200の座標系で描き、各所で使う
def thread(y=60, w=1200, seed=0):
    import random
    r = random.Random(seed)
    pts = [(0, y)]
    x = 0
    while x < w:
        x += r.randint(140, 260)
        pts.append((min(x, w), y + r.randint(-9, 9)))
    d = f"M{pts[0][0]} {pts[0][1]}"
    for (x0, y0), (x1, y1) in zip(pts, pts[1:]):
        cx = (x0 + x1) / 2
        d += f" C{cx} {y0} {cx} {y1} {x1} {y1}"
    return d

def head(title, desc, page, root=""):
    robots = '<meta name="robots" content="noindex, nofollow">\n' if (SITE["noindex"] or page.startswith("m-") or page == "welcome") else ""
    return f"""<!doctype html>
<html lang="ja">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{e(title)}</title>
<meta name="description" content="{e(desc)}">
<meta name="claude:search" content="オンラインシェア型書店「伏線」。全国のシェア型書店の棚主がつながるオンラインコミュニティの案内と、合言葉つきのメンバーサイト。生成りの紙に紺と橙、紙の下を一本の線が走る。">
{robots}<link rel="icon" href="{root}favicon.svg" type="image/svg+xml">
<link rel="preconnect" href="https://fonts.googleapis.com">
<link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link href="{FONTS}" rel="stylesheet">
<link rel="stylesheet" href="{root}v6.css">
</head>
<body class="p-{page}">
"""

def header(root="", members=False):
    if members:
        nav = """<a href="#start">はじめに</a><a href="#rules">お約束</a><a href="#shelf">本棚</a><a href="#slack">Slack</a><a href="#zoom">Zoom</a><a href="#list">棚主一覧</a><a href="#notes">伏線ノート</a><a href="#admin">手続き</a><a class="out" href="/members/logout">閉じる</a>"""
        sub = "メンバーサイト"
    else:
        nav = """<a href="#about">コンセプト</a><a href="#do">できること</a><a href="shelves">本棚</a><a href="#line">全国の棚</a><a href="#price">料金</a><a href="#flow">参加の流れ</a><a href="#faq">よくある質問</a><a class="cta" href="#join">参加する</a>"""
        sub = SITE["kind"]
    return f"""<header class="hd"><div class="wide">
<a class="brand" href="{root or './'}"><small>{e(sub)}</small><img src="{root}img/logo-ink-sm.png" alt="{e(SITE['name'])}" width="600" height="191"></a>
<button class="menu" aria-label="メニュー" aria-expanded="false"><i></i><i></i></button>
<nav class="nav">{nav}</nav>
</div></header>
"""

def foot(root=""):
    m = SITE["mail"]
    contact = f'<a href="mailto:{e(m)}">お問合わせ</a>' if m else f'<a href="{root}legal">お問合わせ</a>'
    return f"""<footer class="ft"><div class="wide">
<div class="colophon">
<p class="t"><small>{e(SITE['kind'])}</small><img src="{root}img/logo-ink-sm.png" alt="{e(SITE['name'])}" width="600" height="191"></p>
<p>運営　合同会社拵える（山口県宇部市・シェア型書店 工夫舎ブックアパートメント）</p>
<p><a href="{root}legal">特定商取引法に基づく表記・お約束</a>　{contact}　<a href="{root}members">メンバーサイト</a></p>
</div>
<svg class="ft-line" viewBox="0 0 1200 40" preserveAspectRatio="none" aria-hidden="true"><path d="{thread(20, 1200, 9)}"/></svg>
</div></footer>
<script>
(function(){{
 var b=document.querySelector('.menu'),n=document.querySelector('.nav');
 if(b){{b.addEventListener('click',function(){{var o=document.body.classList.toggle('nav-open');b.setAttribute('aria-expanded',o)}});
 n.addEventListener('click',function(ev){{if(ev.target.tagName==='A'){{document.body.classList.remove('nav-open');b.setAttribute('aria-expanded',false)}}}})}}
 var els=document.querySelectorAll('.rv');
 if(!('IntersectionObserver' in window)){{els.forEach(function(x){{x.classList.add('in')}})}}
 else{{var io=new IntersectionObserver(function(es){{es.forEach(function(en){{if(en.isIntersecting){{en.target.classList.add('in');io.unobserve(en.target)}}}})}},{{rootMargin:'0px 0px -10% 0px',threshold:.1}});els.forEach(function(x){{io.observe(x)}})}}
 // 線を引く：見えたら stroke を描く
 var ls=document.querySelectorAll('svg.draw path');
 ls.forEach(function(p){{var L=p.getTotalLength();p.style.strokeDasharray=L;p.style.strokeDashoffset=L}});
 if('IntersectionObserver' in window){{var io2=new IntersectionObserver(function(es){{es.forEach(function(en){{if(en.isIntersecting){{en.target.classList.add('go');io2.unobserve(en.target)}}}})}},{{threshold:.2}});document.querySelectorAll('svg.draw').forEach(function(s){{io2.observe(s)}})}}
 else{{document.querySelectorAll('svg.draw').forEach(function(s){{s.classList.add('go')}})}}
}})();
</script>
</body>
</html>
"""

# ───────────────────────── 公式トップ
def route_map():
    bypref = collections.OrderedDict()
    for s in SHOPS: bypref.setdefault(s["pref"], []).append(s)
    out = []
    for rname, prefs in REGIONS:
        shops = [s for p in prefs for s in bypref.get(p, [])]
        if not shops: continue
        have = sum(1 for s in shops if s["name"] in MEMBER_SHOPS)
        rows = []
        for p in prefs:
            for s in bypref.get(p, []):
                on = s["name"] in MEMBER_SHOPS
                url = s.get("url") or ""
                href = ("https://" + url) if url and not url.startswith("http") else url
                nm = f'<a href="{e(href)}" target="_blank" rel="noopener">{e(s["name"])}</a>' if href else e(s["name"])
                rows.append(f'<li class="st{" on" if on else ""}"><i></i><span class="p">{e(short_pref(p))}</span><span class="n">{nm}</span><span class="c">{e(s["city"])}</span>{"<span class=\"tag\">棚主がいます</span>" if on else ""}</li>')
        out.append(f"""<details class="reg rv"{" open" if have else ""}>
<summary><span class="r">{e(rname)}</span><span class="cnt">{len(shops)}店</span><span class="hv">{("伏線 " + str(have) + "本") if have else "まだ線がありません"}</span><b class="tri"></b></summary>
<ul class="line">{''.join(rows)}</ul>
</details>""")
    return "".join(out)

def page_index():
    b, off = PRICE["base"], PRICE["off"]
    return head(f"{SITE['kind']} {SITE['name']}｜{SITE['tag']}",
                "シェア型書店に棚を借りている人、借りていた人、これから借りたい人。全国の棚主がひとつの本棚に並ぶ、オンラインの場所です。月500円。工夫舎ブックアパートメントの棚主は無料。",
                "home") + header() + f"""
<section class="hero">
<svg class="thread draw" viewBox="0 0 1200 420" preserveAspectRatio="none" aria-hidden="true"><path d="{thread(210, 1200, 1)}"/></svg>
<div class="inner">
<p class="kind rv in">{e(SITE['kind'])}</p>
<h1 class="name"><img src="img/logo-ink.png" alt="伏線" width="1600" height="510"></h1>
<p class="en">{e(SITE['en'])}</p>
<p class="lead">一冊の本に出会うように、誰かと出会う。<br>本を介して人と人が巡り合う、オンラインシェア型書店です。</p>
<div class="cta-row">
<a class="btn" href="#join">参加する<small>月{b:,}円・工夫舎BAの棚主は無料</small></a>
<a class="lnk" href="#about">コンセプトを読む</a>
</div>
</div>
<p class="scroll"><span>線をたどる</span></p>
</section>

<section id="about" class="sec">
<div class="inner">
<h2 class="h rv"><small>コンセプト</small>まだ知らない物語が、<br>ここで重なる。</h2>
<div class="concept rv">
<p>一冊の本に出会うように、誰かと出会う。</p>
<p>それぞれに異なる人生を歩み、異なる物語を持つ私たち。たまたま好きになった本や、心に残った言葉が、まだ見ぬ誰かとの不思議な縁になることがあるはずです。</p>
<p>「伏線」は、本を介して人と人が巡り合う、オンラインシェア型書店です。</p>
<p>自分だけの本棚を持ち、好きな本を並べ、誰かの本棚を訪ねる。本を通じて、その人の感性や価値観、これまでの人生に少しだけ触れてみる。</p>
<p>何気なく並べた一冊が、いつか大切な誰かとの出会いにつながるかもしれない。</p>
<p>今日の小さな営みが、これからの人生の伏線になることを願って。</p>
</div>
<h3 class="sub rv">棚主ひとりひとりが、誰かの伏線になる。</h3>
<div class="cols3">
<div class="col rv"><b>01</b><h3>棚を借りている人は、もう本屋さん</h3><p>全国に{len(SHOPS)}店のシェア型書店があり、その棚のひとつひとつに人がいます。隣の棚の人とは話せても、別の町の棚主とは出会えない。ここは、その人たちが互いに見える場所です。</p></div>
<div class="col rv"><b>02</b><h3>線は、棚を離れても切れない</h3><p>一度どこかの棚にいた人は、退去したあとも参加できます。棚を持っていなくても、持っていたことのある人も、これから持ちたい人も。線は紙の下を走っていて、見えないだけです。</p></div>
<div class="col rv"><b>03</b><h3>何をしてもいい</h3><p>ZINEをつくる、詩や短歌を出す、noteを書く、読書会をひらく、旅先の本屋に寄る。決まりは「本と人を大切に」だけ。いま張った線が、いつどこで効いてくるかは、あとになって分かります。</p></div>
</div>
</div>
</section>

<section id="do" class="sec band">
<div class="inner">
<h2 class="h rv"><small>できること</small>参加すると、こうなります</h2>
<ul class="do">
<li class="rv"><span class="k">本棚</span><h3>自分だけの本棚</h3><p>このサイトの中に、あなたの本棚ができます。好きな本を並べ、一冊ごとにひとこと。誰かの本棚を訪ねて、その人の感性に少しだけ触れる。</p></li>
<li class="rv"><span class="k">Slack</span><h3>棚主だけの部屋</h3><p>はじめまして、きょうの棚、つくる、各地の本屋、談話室。文章でも写真でも。見るだけの日があっていい。</p></li>
<li class="rv"><span class="k">Zoom</span><h3>いつでも使える部屋</h3><p>鍵のかかっていないZoomの部屋がひとつ。読書会にも、作業にも、ただ誰かと話したい夜にも。</p></li>
<li class="rv"><span class="k">往来</span><h3>全国への行き来</h3><p>旅先で、名前を知っている棚主の店に寄る。自分の町に来た人を迎える。線が見えていると、知らない町が知っている町になる。</p></li>
</ul>
<p class="note rv" style="margin-top:34px">ほかに、「あとで効いてきそう」を置いておく伏線ノート、月にいちどの読書会など。決まりは「本と人を大切に」だけ。</p>
</div>
</section>

<section id="line" class="sec">
<div class="inner">
<h2 class="h rv"><small>全国の棚</small>一本の線で、{len(SHOPS)}店をつなぐ</h2>
<p class="note rv">北から南へ、いまある（と分かっている）シェア型書店を一本の路線図にしました。橙の駅には、伏線のメンバーがいます。あなたのお店が駅になると、線が一本増えます。</p>
<div class="map">{route_map()}</div>
<p class="src rv">出典：本のある場所研究会「日本全国・シェア型書店リスト」（2026年10月版）を元に作成。漏れ・誤りは<a href="{e(LINK['list'])}" target="_blank" rel="noopener">元のリスト</a>またはお問合わせへ。</p>
</div>
</section>

<section id="price" class="sec band">
<div class="inner">
<h2 class="h rv"><small>料金</small>月500円。工夫舎の棚主は、そのまま。</h2>
<div class="price rv">
<div class="main">
<p class="lab">参加費（月額・税込）</p>
<p class="num"><span class="yen">¥</span>{b:,}</p>
<p class="per">毎月、同じ日に。入会金はありません。いつでもやめられます。</p>
</div>
<div class="off">
<p class="lab">工夫舎ブックアパートメントの棚主</p>
<p class="num"><span class="yen">¥</span>0</p>
<p class="per">棚代に含まれています。申込は要りません。運営から招待をお送りします。</p>
</div>
</div>
<ul class="fine rv">
<li>伏線は、山口県宇部市のシェア型書店「工夫舎ブックアパートメント」がひらいている場所です。工夫舎の棚主は、棚を借りているあいだ、そのまま伏線のメンバーです。</li>
<li>ほかの町のシェア型書店の棚主も、以前どこかの棚にいた人も、まだ棚を持っていない人も、同じ月{b:,}円。どこの棚主かは、はじめましてのときに教えてください。</li>
<li>工夫舎の棚を離れたあとも、月{b:,}円で続けられます。一度どこかの棚にいた人を、同じ仲間として扱いたいからです。</li>
<li>解約はいつでも。解約した月の末日まで参加でき、日割りの返金はありません。</li>
</ul>
</div>
</section>

<section id="flow" class="sec">
<div class="inner">
<h2 class="h rv"><small>参加の流れ</small>5分で、線が一本引けます</h2>
<ol class="flow">
<svg class="flow-line draw" viewBox="0 0 1200 40" preserveAspectRatio="none" aria-hidden="true"><path d="{thread(20, 1200, 4)}"/></svg>
<li class="rv"><b>1</b><h3>申し込む</h3><p>下のボタンから、カードで決済。屋号と、お店の名前（あれば）を書く欄があります。工夫舎ブックアパートメントの棚主は、この手続きは要りません。運営から招待が届きます。</p></li>
<li class="rv"><b>2</b><h3>合言葉を受け取る</h3><p>決済が終わると、登録したメールアドレスにメンバーサイトの合言葉が届きます。</p></li>
<li class="rv"><b>3</b><h3>本棚をつくる</h3><p>メンバーサイトから、本棚に並べる本を登録。Slackの「#はじめまして」にもひとこと。それで、あなたの本棚がひらき、路線図に駅が灯ります。</p></li>
</ol>
</div>
</section>

<section id="faq" class="sec band">
<div class="inner narrow">
<h2 class="h rv">よくある質問</h2>
<details class="qa rv"><summary>棚を借りていなくても入れますか</summary><p>入れます。借りていたことのある人も、これから借りたい人も。料金は同じ月{b:,}円です。</p></details>
<details class="qa rv"><summary>工夫舎ブックアパートメントの棚主です</summary><p>申込は要りません。棚代に含まれています。運営（根来）から、合言葉とSlackの招待をお送りします。届いていなければ、店で声をかけてください。</p></details>
<details class="qa rv"><summary>Slackを使ったことがありません</summary><p>メンバーサイトに、入り方から書き方までの案内があります。LINEのグループが使えれば大丈夫です。</p></details>
<details class="qa rv"><summary>他のシェア型書店に棚を出せますか</summary><p>棚の相互乗り入れは、いまはありません。ここは人がつながる場所で、棚の仲介はしていません。</p></details>
<details class="qa rv"><summary>見るだけでもいいですか</summary><p>いいです。書かない月があっていい。ただ、自己紹介だけはお願いしています。誰がいるか分かることが、この場所のいちばんの価値だからです。</p></details>
<details class="qa rv"><summary>やめたいときは</summary><p>お客様ページからいつでも解約できます。その月の末日まで参加でき、翌月から請求が止まります。</p></details>
<details class="qa rv"><summary>うちの店がリストにありません</summary><p>お問合わせから教えてください。路線図に駅を足します。</p></details>
</div>
</section>

<section id="join" class="sec join">
<svg class="thread2 draw" viewBox="0 0 1200 200" preserveAspectRatio="none" aria-hidden="true"><path d="{thread(100, 1200, 7)}"/></svg>
<div class="inner">
<h2 class="h rv">線を、一本。</h2>
<p class="rv">月{b:,}円。いつでもやめられます。工夫舎の棚主は、申込不要です。</p>
<a class="btn big rv" href="{e(LINK['pay'])}">申し込む<small>カード決済・Stripe</small></a>
<p class="tiny rv">決済画面に「屋号」と「お店の名前」の欄があります。いまどこかの棚主の方は、お店の名前を書いてください。</p>
</div>
</section>
""" + foot()


# ───────────────────────── 本棚（公開）
def shelf_card(s):
    books = "".join(f'<li><b>{e(b.get("title",""))}</b>{("<small>" + e(b["author"]) + "</small>") if b.get("author") else ""}{("<p>" + e(b["note"]) + "</p>") if b.get("note") else ""}</li>' for b in s.get("books", []))
    shop = e(s.get("shop","")) if s.get("shop") else "棚なし・オンライン参加"
    return f"""<article class="shelf rv" id="s-{e(s.get('id',''))}">
<header><span class="area">{e(s.get('area',''))}</span><h3>{e(s.get('owner',''))}</h3><p class="shop">{shop}</p></header>
{("<p class=\"intro\">" + e(s["intro"]) + "</p>") if s.get("intro") else ""}
<ol class="books">{books}</ol>
</article>"""

def page_shelves():
    cards = "".join(shelf_card(s) for s in SHELVES)
    empty = "" if SHELVES else '<p class="empty rv">まだ本棚はありません。最初の一棚は、あなたのものかもしれません。</p>'
    return head(f"本棚｜{SITE['name']}", "伏線に参加している人たちの本棚。好きな本と、ひとこと。", "shelves") + header() + f"""
<section class="mhero">
<svg class="thread draw" viewBox="0 0 1200 200" preserveAspectRatio="none" aria-hidden="true"><path d="{thread(130, 1200, 5)}"/></svg>
<div class="inner">
<p class="kind">{e(SITE['kind'])} {e(SITE['name'])}</p>
<h1>本棚</h1>
<p class="lead">参加している人たちの本棚。好きな本を数冊と、ひとこと。誰かの本棚を訪ねて、その人の感性に少しだけ触れる。</p>
</div>
</section>
<section class="sec">
<div class="inner">
<div class="shelves" id="shelves">{cards}{empty}</div>
<p class="src rv" style="margin-top:50px">本棚に本を並べられるのは参加者だけです。<a href="./#join">参加する</a></p>
</div>
</section>
<script>
(function(){{
 var api={json.dumps(SHELF_API)};if(!api)return;
 fetch(api).then(function(r){{return r.json()}}).then(function(j){{
  var list=(j.shelves||[]);if(!list.length)return;var w=document.getElementById('shelves');w.innerHTML='';
  var esc=function(s){{return String(s==null?'':s).replace(/[&<>"]/g,function(c){{return{{'&':'&amp;','<':'&lt;','>':'&gt;','"':'&quot;'}}[c]}})}};
  list.forEach(function(s){{var a=document.createElement('article');a.className='shelf in';
   a.innerHTML='<header><span class="area">'+esc(s.area)+'</span><h3>'+esc(s.owner)+'</h3><p class="shop">'+(s.shop?esc(s.shop):'棚なし・オンライン参加')+'</p></header>'+(s.intro?'<p class="intro">'+esc(s.intro)+'</p>':'')+'<ol class="books">'+(s.books||[]).map(function(b){{return '<li><b>'+esc(b.title)+'</b>'+(b.author?'<small>'+esc(b.author)+'</small>':'')+(b.note?'<p>'+esc(b.note)+'</p>':'')+'</li>'}}).join('')+'</ol>';w.appendChild(a)}});
 }}).catch(function(){{}});
}})();
</script>
""" + foot()

# ───────────────────────── 決済後
def page_welcome():
    return head(f"ようこそ｜{SITE['name']}", "お支払いが完了しました。メンバーサイトへの入り方。", "welcome") + header() + f"""
<section class="page"><div class="inner narrow prose">
<p class="kind">{e(SITE['kind'])} {e(SITE['name'])}</p>
<h1>線が、一本引かれました。</h1>
<p>お支払いが完了しました。ここから先はメンバーサイトに書いてあります。</p>
<div class="kv">
<p class="lab">メンバーサイトの合言葉</p>
<p>登録したメールアドレス宛に、合言葉とSlackの招待をお送りします。届くまで少しお待ちください（数分〜、手動でお送りする場合は当日中）。届かないときは迷惑メールを見て、それでもなければ<a class="u" href="legal">お問合わせ</a>へ。</p>
<a class="btn" href="members">メンバーサイトをひらく</a>
</div>
<h2>このあと</h2>
<ol>
<li>メンバーサイトの「はじめに」を読む（3分）</li>
<li>Slackに入り、「#はじめまして」に屋号・お店・好きな本を一冊</li>
<li>いつでも使えるZoomの部屋のURLを、どこかに控えておく</li>
</ol>
<h2>解約・カードの変更</h2>
<p>お客様ページから、いつでも。登録したメールアドレスを入力すると、ログイン用のリンクが届きます。<br><a class="u" href="{e(LINK['portal'])}">お客様ページをひらく</a></p>
</div></section>
""" + foot()

# ───────────────────────── 特商法・お約束
def page_legal():
    b, off = PRICE["base"], PRICE["off"]
    mail = e(SITE["mail"]) if SITE["mail"] else "（公開前に記入）"
    return head(f"特定商取引法に基づく表記・お約束｜{SITE['name']}", "運営者情報、料金、支払い方法、解約について。", "legal") + header() + f"""
<section class="page"><div class="inner narrow prose">
<h1>特定商取引法に基づく表記</h1>
<dl>
<dt>販売事業者</dt><dd>合同会社拵える</dd>
<dt>代表者</dt><dd>根来正樹</dd>
<dt>所在地</dt><dd>〒755-0032 山口県宇部市寿町二丁目6-13（工夫舎）</dd>
<dt>電話番号</dt><dd>090-8361-7384（お問合わせはメールでお願いします）</dd>
<dt>メールアドレス</dt><dd>{mail}</dd>
<dt>サービス名</dt><dd>{e(SITE['kind'])} {e(SITE['name'])}（オンラインコミュニティ）</dd>
<dt>料金</dt><dd>月額{b:,}円（税込）。入会金なし。工夫舎ブックアパートメントの棚主は、棚の利用料に含まれるため無料。</dd>
<dt>料金以外の費用</dt><dd>インターネット接続にかかる通信費はお客様のご負担です。</dd>
<dt>支払い方法</dt><dd>クレジットカード（Stripe）。申込時に初回分を決済し、以後毎月同じ日に自動で決済されます。</dd>
<dt>提供時期</dt><dd>決済完了後、登録のメールアドレスにメンバーサイトの合言葉とSlackの招待をご案内します（原則当日中）。</dd>
<dt>解約</dt><dd>お客様ページからいつでも解約できます。解約した月の末日まで利用でき、翌月以降の請求は発生しません。</dd>
<dt>返金</dt><dd>サービスの性質上、お支払い済みの料金の返金はいたしません（日割りもありません）。</dd>
</dl>
<h2>参加にあたってのお約束</h2>
<ul>
<li>Slack上の投稿は参加者のものです。無断で外に持ち出さないでください。</li>
<li>本と人を大切にする場所です。営業目的だけの投稿、他の参加者への迷惑行為があった場合は、参加をお断りすることがあります。</li>
<li>棚主割引は自己申告です。棚を離れたあとも割引は続きますが、一度も棚を借りたことのない方は通常料金でお願いします。</li>
<li>合言葉とSlackの招待リンクは、参加者以外に渡さないでください。</li>
</ul>
<h2>個人情報について</h2>
<p>お預かりした氏名・メールアドレス・屋号・お店の名前は、このサービスの運営（決済、Slackへの招待、ご連絡、メンバーサイトの棚主一覧への掲載）にのみ使います。決済情報はStripe社が保管し、当社はカード番号を保持しません。掲載を望まない項目があれば、メールでお知らせください。</p>
</div></section>
""" + foot()

# ───────────────────────── メンバーサイト
def members_list():
    if not MEMBERS:
        return '<p class="empty">まだ誰も並んでいません。</p>'
    rows = []
    for m in MEMBERS:
        rows.append(f"""<li class="mem rv"><span class="area">{e(m.get('area',''))}</span>
<span class="who"><b>{e(m.get('name',''))}</b>{('<small>Slack: ' + e(m['slack']) + '</small>') if m.get('slack') else ''}</span>
<span class="shop">{e(m.get('shop','')) or '（棚なし・オンライン参加）'}</span>
<span class="say">{e(m.get('say',''))}</span></li>""")
    return f'<ul class="mems">{"".join(rows)}</ul>'

def notes_list():
    if not NOTES:
        return '<p class="empty">まだ一本も拾い上げていません。最初の伏線は、あなたの投稿かもしれません。</p>'
    rows = "".join(f'<li class="nt rv"><time>{e(n["date"])}</time><p>{e(n["text"])}</p><span class="by">{e(n.get("who",""))}{("・" + e(n["from"])) if n.get("from") else ""}</span></li>' for n in NOTES)
    return f'<ul class="notes">{rows}</ul>'

def page_members():
    return head(f"メンバーサイト｜{SITE['name']}", "伏線のメンバーサイト。Slackの入り方、Zoomの部屋、棚主一覧、伏線ノート。", "m-home", root="../") + header(root="../", members=True) + f"""
<section class="mhero">
<svg class="thread draw" viewBox="0 0 1200 200" preserveAspectRatio="none" aria-hidden="true"><path d="{thread(130, 1200, 2)}"/></svg>
<div class="inner">
<p class="kind">{e(SITE['kind'])} {e(SITE['name'])}</p>
<h1>メンバーサイト</h1>
<p class="lead">ここは参加している人だけの場所です。合言葉とSlackの招待は、外に出さないでください。</p>
</div>
</section>

<section id="start" class="sec">
<div class="inner narrow prose">
<h2 class="h rv"><small>はじめに</small>ようこそ、伏線へ</h2>
<p class="rv">ここは、工夫舎ブックアパートメントの棚主と、全国のシェア型書店の棚主が、同じ部屋にいる場所です。<br>棚を持っている人も、持っていた人も、これからの人も。<br>はじめは少し緊張するかもしれません。でも大丈夫。ここでは、急がなくていい、たくさん書かなくていい。<br>読むだけの日があっていい。一冊の本を手に取るくらいの気軽さで、覗いてみてください。</p>
</div>
</section>

<section id="rules" class="sec band">
<div class="inner narrow prose">
<h2 class="h rv"><small>お約束</small>伏線のお約束</h2>
<ol class="rules">
<li class="rv"><div><b>感じ方に、正解はありません</b><p>本の読み方も、棚のつくり方も、人それぞれ。うまく言えなくても大丈夫。あなたが感じたことに、ちゃんと意味があります。</p></div></li>
<li class="rv"><div><b>自分のペースで</b><p>毎日来なくていい。書かずに読むだけでもいい。「わたしにとってちょうどいい距離感」を大事にしてください。</p></div></li>
<li class="rv"><div><b>人の言葉と棚には、やわらかいまなざしで</b><p>比べたり、採点したりしない。はじめての人が来たら、まず「ようこそ」を。おたがいの棚が安心して育つ空気を、一緒につくっていけたら嬉しいです。</p></div></li>
<li class="rv"><div><b>ここでの話は、ここに置いておく</b><p>棚の裏側の話や、お店の事情は、その人にとって大切なものです。ここで聞いたことを、本人の了承なく外で共有することはご遠慮ください。</p></div></li>
<li class="rv"><div><b>人のお店の悪口と、本の値段の話はしない</b><p>どちらも、本屋どうしの集まりでいちばん場が冷えるもの。ここではなしにしましょう。</p></div></li>
</ol>
<p class="rv close">まだ知らない物語が、ここで重なりますように。</p>
</div>
</section>

<section id="first" class="sec">
<div class="inner narrow prose">
<h2 class="h rv"><small>はじめの一歩</small>最初の3つ</h2>
<ol class="first">
<li class="rv"><b>1</b><div><h3>Slackに入る</h3><p>下の招待リンクから。工夫舎ブックアパートメントの棚主の方は、運営から届いた招待でも入れます。名前は屋号でも本名でも。プロフィールの「役職」欄にお店の名前を入れておくと、誰がどこの棚か分かります。写真は顔でも、棚でも。</p><a class="btn" href="{e(LINK['slack'])}">Slackの招待リンクをひらく</a></div></li>
<li class="rv"><b>2</b><div><h3>「#はじめまして」にひとこと</h3><p>屋号（またはお名前）・いま（または以前）のお店・好きな本を一冊。棚の写真があれば一枚。長くなくていい。これで棚主一覧に並びます。</p></div></li>
<li class="rv"><b>3</b><div><h3>Zoomの部屋のURLを控える</h3><p>下にあります。鍵はかかっていません。使うときはSlackの「#いつでもズーム」にひとこと。</p></div></li>
</ol>
</div>
</section>

<section id="shelf" class="sec band">
<div class="inner narrow prose">
<h2 class="h rv"><small>本棚</small>自分の本棚をつくる</h2>
<p class="rv">公式サイトの「本棚」に、あなたの棚ができます。好きな本を1〜5冊、一冊ごとにひとこと。本の紹介文というより、「なぜこれが手元にあるのか」を書いてもらえると、その人らしさが出ます。</p>
<div class="kv rv">
<a class="btn" href="{e(FORM_SHELF)}" target="_blank" rel="noopener">本棚登録フォームをひらく</a>
<p class="tiny">フォームの内容は運営が確認してから公開します（翌日〜数日）。並べ替え・入れ替えは、同じフォームから送り直してください。古いものと差し替えます。</p>
</div>
<ul class="tips rv">
<li><b>公開されるもの：</b>屋号（またはお名前）、お店の名前、地域、自己紹介、本と一言。メールアドレスは公開しません。</li>
<li><b>非公開にしたい項目</b>があれば、フォームの最後の欄に書いてください。</li>
<li><b>写真は要りません。</b>背表紙の文字だけで並ぶ棚にしています。</li>
</ul>
</div>
</section>

<section id="slack" class="sec">
<div class="inner narrow prose">
<h2 class="h rv"><small>Slack</small>部屋の案内</h2>
<p class="rv">Slackは「チャンネル」という部屋に分かれた掲示板です。LINEのグループが部屋ごとに分かれていると思ってください。全部読まなくていい。自分に関係ある部屋だけ覗けばいい。</p>
<p class="rv tiny">★ のついた部屋は、特にみなさんに動かしてほしい部屋です。</p>
<dl class="rooms rv">
<dt>#はじめまして</dt><dd>自己紹介の部屋。屋号（またはお名前）、いままたは以前のお店、好きな本を一冊。棚の写真があれば一枚。新しい人が来たら、みなさんあたたかく迎えてください。</dd>
<dt>#きょうの棚 <i>★</i></dt><dd>棚の入れ替え、売れた本、きょう積んだ一冊、棚の前で起きたこと。写真一枚とひとことで。「この本よかった」のおすすめもここで。</dd>
<dt>#伏線 <i>★</i></dt><dd>「これ、あとで効いてきそう」を置いておく部屋。読みかけの本、気になった人、まだ形にならない企画、いま感じていること。うまく言葉にならなくても大丈夫。残したい投稿の貼り直しもここへ。</dd>
<dt>#つくる <i>★</i></dt><dd>ZINE、詩、短歌、note、写真、本づくり。何をやってもいい部屋。できたものも、途中のものも。「誰かに見てほしいな」と思ったら、えいっとここへ。</dd>
<dt>#各地の本屋</dt><dd>旅先で寄った本屋、自分の町のシェア型書店の様子、他の町の棚主への質問。「◯◯に行くんだけど、どこがいい？」もここで。知らない町が、知っている町になる部屋。</dd>
<dt>#談話室</dt><dd>なんでも雑談。本と関係なくてもいい。おいしかったもの、見た映画、今日の天気。メンバー企画の案内や「こんなことやってみたい」の声かけもここで。</dd>
<dt>#いつでもズーム</dt><dd>鍵のかかっていないZoomの部屋を使うときの声かけ。「いまいます」「◯時から読書会」「作業します、誰かどうぞ」。先に誰かがいたら相席で。</dd>
<dt>#お知らせ</dt><dd>運営（根来）からのお知らせ。月にいちどの読書会、イベント、サイトの更新など。返信はスレッドで。</dd>
</dl>
<h3 class="rv">プロフィールの設定</h3>
<ul class="tips rv">
<li><b>表示名：</b>屋号でも本名でも。「屋号／お名前」の形だと、どちらでも呼べます。</li>
<li><b>役職：</b>お店の名前と町（例：工夫舎ブックアパートメント・宇部）。誰がどこの棚か、ひと目で分かります。</li>
<li><b>写真：</b>顔でも、棚の写真でも。おたがいの存在が少し身近になるので、無理のない範囲で。</li>
</ul>
<h3 class="rv">使い方のコツ</h3>
<ul class="tips rv">
<li><b>スレッドで返す。</b>投稿にマウスを乗せる（スマホは長押し）と出る「スレッドで返信」から。部屋が流れません。</li>
<li><b>絵文字で返事をする。</b>読んだよ、いいね、は絵文字ひとつでいい。文章を書かなくていい。</li>
<li><b>名前を呼ぶときは @。</b>「@」のあとに名前を打つと相手に通知が行きます。</li>
<li><b>通知は絞る。</b>右上の自分のアイコン →「環境設定」→「通知」で、「ダイレクトメッセージとメンションのみ」にしておくと静かです。</li>
<li><b>古い投稿は消えます。</b>無料プランのため、しばらく経つと見られなくなります。残したいものは「#伏線」に貼り直すか、運営が月にいちど「伏線ノート」に拾い上げます。</li>
</ul>
</div>
</section>

<section id="zoom" class="sec band">
<div class="inner narrow prose">
<h2 class="h rv"><small>Zoom</small>いつでも使える部屋</h2>
<p class="rv">鍵のかかっていない部屋がひとつあります。運営がいなくても入れます。読書会、作業、ただ話したい夜に。</p>
<div class="kv rv">
<a class="btn" href="{e(LINK['zoom'])}" target="_blank" rel="noopener">Zoomの部屋に入る</a>
<p class="tiny">使うときは Slack の「#いつでもズーム」に「いまいます」「◯時から読書会」とひとこと。先に誰かがいたら、相席で。</p>
</div>
<ul class="tips rv">
<li>録画はしません。残したい話は、話したあとで文章にして「#伏線」へ。</li>
<li>カメラはオフでもかまいません。</li>
<li>人の店の悪口と、本の値段の話は、この部屋ではしない。</li>
</ul>
</div>
</section>

<section id="list" class="sec">
<div class="inner">
<h2 class="h rv"><small>棚主一覧</small>いま、誰がいるか</h2>
<p class="note rv">「#はじめまして」に書いてもらった内容から、運営が足していきます。載せたくない項目があれば、運営までDMを。</p>
{members_list()}
</div>
</section>

<section id="notes" class="sec band">
<div class="inner narrow">
<h2 class="h rv"><small>伏線ノート</small>あとで効いてきそうなもの</h2>
<p class="note rv">Slackに流れていった言葉のうち、「これはあとで回収されそうだ」と思ったものを、月にいちど運営が拾い上げます。回収されたら、そのことも書きます。</p>
{notes_list()}
</div>
</section>

<section id="admin" class="sec">
<div class="inner narrow prose">
<h2 class="h rv"><small>手続き</small>解約・カード変更・ご連絡</h2>
<dl class="adm rv">
<dt>解約・カードの変更</dt><dd><a class="u" href="{e(LINK['portal'])}" target="_blank" rel="noopener">お客様ページ（Stripe）</a>から。ひとこと残していきたい方は<a class="u" href="{e(FORM_LEAVE)}" target="_blank" rel="noopener">退会・変更の申請フォーム</a>へ。登録したメールアドレスを入れると、ログイン用のリンクが届きます。解約した月の末日まで参加できます。</dd>
<dt>工夫舎ブックアパートメントの棚主の方</dt><dd>伏線の参加費は棚代に含まれています。手続きは要りません。棚を離れたあとも続けたいときは、月500円に切り替えます（運営にひとこと。決済リンクをお送りします）。</dd>
<dt>棚主になった／棚を離れた</dt><dd>料金は変わりません（月500円のまま）。棚主一覧の表示だけ直すので、Slackで運営にひとこと。</dd>
<dt>うまくいかないとき</dt><dd>Slackに入れない、合言葉が通らない、決済のことなど、何でも。Slackの運営宛DMか、<a class="u" href="../legal">お問合わせ</a>から。</dd>
</dl>
</div>
</section>
""" + foot(root="../")

os.makedirs(os.path.join(HERE, "members"), exist_ok=True)
for fn, fx in [("index.html", page_index), ("shelves.html", page_shelves), ("welcome.html", page_welcome), ("legal.html", page_legal), (os.path.join("members", "index.html"), page_members)]:
    with open(os.path.join(HERE, fn), "w", encoding="utf-8") as f:
        f.write(fx())
    print("wrote", fn)
