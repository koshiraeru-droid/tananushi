# -*- coding: utf-8 -*-
"""v2（紙と背表紙）。python3 build2.py で v2.html を書き出す。名前・リンク・料金は build.py から読む"""
import os, importlib.util, html as _h
HERE = os.path.dirname(os.path.abspath(__file__))
spec = importlib.util.spec_from_file_location("b", os.path.join(HERE, "build.py"))
B = importlib.util.module_from_spec(spec); spec.loader.exec_module(B)
SITE, LINK, PRICE = B.SITE, B.LINK, B.PRICE
e = lambda s: _h.escape(s, quote=True)

# 背表紙：参加した人を足していく（屋号, お店, 色クラス, 形）
SPINES = [
    ("工夫舎ブックアパートメント", "山口・宇部", "c6", "wide"),
]
# まだ誰もいない棚に、例として並べる背表紙（屋号は入れない。空の背表紙）
EMPTY = [("c1","" ),("c2","tall"),("c3",""),("c4","short"),("c5",""),("c7","tall"),("c8",""),("c9","short"),("c10",""),("c2",""),("c1","tall"),("c4",""),("c3","short"),("c8",""),("c5","tall"),("c9",""),("c7",""),("c10","short")]

CLUBS = [
    ("ZINE部", "自分の棚に置く一冊を、つくる。刷るところまで一緒に。", "募集中"),
    ("詩歌部", "短歌・俳句・詩。月にひとつ出して、読みあう。", "募集中"),
    ("読書会部", "Zoomの部屋で、月に一冊。選ぶのは持ち回り。", "募集中"),
    ("note部", "棚のこと、本のことを書く。書いたら貼る。", "募集中"),
    ("選書部", "テーマをひとつ決めて、全国の棚から一冊ずつ。", "募集中"),
    ("出店部", "文藝市庭などのブックイベントに、一緒に出る。", "募集中"),
]

def spines():
    out = []
    for n, s, c, shape in SPINES:
        out.append(f'<div class="spine {c} {shape}" title="{e(n)}"><span class="t">{e(n)}</span><span class="s">{e(s)}</span></div>')
    for c, shape in EMPTY:
        out.append(f'<div class="spine {c} {shape}"><span class="t"></span><span class="s"></span></div>')
    out.append('<div class="spine you"><span class="t">あなたの一冊</span><span class="s">申込むと並びます</span></div>')
    return "".join(out)

t, o = PRICE["tenant"], PRICE["online"]
html = f"""<!doctype html>
<html lang="ja">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{e(SITE['name'])}｜シェア型書店の棚主がつながる、オンラインの本棚</title>
<meta name="description" content="シェア型書店に棚を借りている人、借りていた人、これから借りたい人。ひとりひとりが、ちいさな本屋さん。全国の棚主がつながるオンラインの本棚です。">
<meta name="claude:search" content="シェア型書店の棚主がつながるオンラインコミュニティ「ちいさな本屋さん」の案内ページ v2。紙の質感に、斜めに重ねた写真と手書きの題、背表紙が並ぶ本棚、部活の一覧、料金、参加の流れ。右端に縦のインデックス。">
<meta name="robots" content="noindex, nofollow">
<link rel="icon" href="favicon.svg" type="image/svg+xml">
<link rel="preconnect" href="https://fonts.googleapis.com">
<link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link href="https://fonts.googleapis.com/css2?family=Klee+One:wght@400;600&family=Zen+Kaku+Gothic+New:wght@400;500;700&display=swap" rel="stylesheet">
<link rel="stylesheet" href="v2.css">
</head>
<body>
<div class="hd"><a class="brand" href="/">{e(SITE['name'])}<small>{e(SITE['en'])}</small></a></div>
<nav class="idx" aria-label="目次">
<a href="#top" class="on">トップ<small>TOP</small></a>
<a href="#tale" class="sp-hide">はじめに<small>ABOUT</small></a>
<a href="#shelf">本棚<small>SHELF</small></a>
<a href="#what" class="sp-hide">できること<small>WHAT</small></a>
<a href="#clubs">部活<small>CLUBS</small></a>
<a href="#plans">料金<small>PLANS</small></a>
<a href="#faq" class="sp-hide">質問<small>FAQ</small></a>
<a href="#join">参加<small>JOIN</small></a>
</nav>
<a class="fab" href="#plans"><i></i>棚に並ぶ</a>

<main>
<section class="hero" id="top">
<div class="stack">
<span class="sticker a">本を選ぶ人、集まれ</span>
<img src="img/shelf-window-md.jpg" alt="窓辺の本棚">
<img src="img/cabinet-md.jpg" alt="木の棚に並ぶ本">
<img src="img/book-table-md.jpg" alt="テーブルの上の一冊">
<span class="sticker b">全国どこからでも</span>
</div>
<div class="hero-t">
<h1>ちいさな<br>本屋さん</h1>
<div><span class="en">{e(SITE['en'])}</span></div>
<p class="lead">シェア型書店に棚を借りている人、借りていた人、これから借りたい人。<br>ひとりひとりが、ちいさな本屋さん。<br>その人たちが、地域をこえて並ぶ本棚です。</p>
<div class="cta">
<a class="btn" href="{e(LINK['pay_500'])}">棚主として参加する<span>いま棚を借りている方　月{t:,}円</span></a>
<a class="btn ghost" href="{e(LINK['pay_980'])}">オンラインで参加する<span>以前借りていた方・これからの方　月{o:,}円</span></a>
</div>
</div>
</section>

<section class="tale" id="tale"><div class="wide">
<div class="big" aria-hidden="true">本を選ぶ人は、もう本屋さん。</div>
<p class="rv">棚をひとつ借りて、本を選んで、</p>
<p class="rv">誰かに手渡している。</p>
<p class="rv">それはもう、ちいさな本屋さんです。</p>
<p class="soft rv" style="margin-top:2em">シェア型書店は全国に増えているのに、そのつながりはお店の中で閉じていて、隣の県の棚主が何を選んでいるかは分かりません。棚を手放したあとは、もっと見えなくなる。</p>
<p class="soft rv">ここは、その人たちをひとつの本棚に並べなおす場所。いま棚がある人は安く、棚はないけれど続けたい人も入れます。一度どこかのシェア型書店と関わった人は、ずっとここにいられます。</p>
</div></section>

<section class="shelf-wrap" id="shelf"><div class="wide">
<h2 class="sec-h rv"><small>SHELF</small>みんなの本棚</h2>
<p class="sec-lead rv">一冊が、ひとり。参加した人の背表紙がここに並んでいきます。</p>
<div class="books rv">{spines()}</div>
<div class="shelf-cap"><span>横にスクロールできます</span><span>{len(SPINES)}人が並んでいます（はじまったばかり）</span></div>
</div></section>

<section id="what"><div class="inner">
<h2 class="sec-h rv"><small>WHAT</small>参加すると、こうなります</h2>
<ul class="note">
<li class="rv"><h3>Slackで、全国の棚主と話せる</h3><p>本のこと、棚のこと、つくっているもののこと。地域ごと・テーマごとの部屋で、いつでも。</p></li>
<li class="rv"><h3>月に一度、オンラインの定例会</h3><p>顔を見て話す時間。遠くの棚主が、何を選んでどう並べているかを聞けます。</p></li>
<li class="rv"><h3>いつでも使えるZoomの部屋</h3><p>参加者ならだれでも開ける部屋をひとつ置いてあります。読書会でも、つくる会でも。</p></li>
<li class="rv"><h3>この本棚に、あなたの一冊が並ぶ</h3><p>屋号と、いま（または以前）のお店。全国の棚主の一覧に載ります。</p></li>
<li class="rv"><h3>本のイベントへの出店案内</h3><p>文藝市庭（山口・宇部）をはじめ、各地のブックイベントの出店枠を、参加者に先に案内します。</p></li>
<li class="rv"><h3>部活で、一緒につくる</h3><p>ZINE、詩歌、読書会、note。ひとりで棚に並べてきたものを、ここでは一緒につくれます。</p></li>
</ul>
</div></section>

<section id="clubs" style="background:var(--paper-2)"><div class="wide">
<h2 class="sec-h rv"><small>CLUBS</small>部活</h2>
<p class="sec-lead rv">部は参加した人が立てます。最初の6つは、こちらで看板だけ出しておきました。どれも、まだ部員ゼロ。</p>
<div class="clubs">
{''.join(f'<div class="club rv"><span class="tag">{e(st)}</span><h3>{e(n)}</h3><p>{e(d)}</p><div class="st">部員 0人</div></div>' for n, d, st in CLUBS)}
</div>
</div></section>

<section id="plans"><div class="wide">
<h2 class="sec-h rv"><small>PLANS</small>料金</h2>
<p class="sec-lead rv">いま棚があるかどうかで、ふたつ。入会金はありません。</p>
<div class="plans">
<div class="plan main rv"><h3>いま、棚を借りている</h3><div class="price">{t:,}円<small>／月</small></div><p>全国のどのシェア型書店でも。申込のときに、お店の名前を教えてください。</p><a class="btn" href="{e(LINK['pay_500'])}">棚主として参加する</a></div>
<div class="plan rv"><h3>以前、借りていた</h3><div class="price">{o:,}円<small>／月</small></div><p>棚は手放したけれど、本を選んで手渡すことは続けたい方。</p><a class="btn" href="{e(LINK['pay_980'])}">オンラインで参加する</a></div>
<div class="plan rv"><h3>これから、借りたい</h3><div class="price">{o:,}円<small>／月</small></div><p>まだ棚はないけれど、棚主たちの中に入ってみたい方。どこの店が空いているかも分かります。</p><a class="btn" href="{e(LINK['pay_980'])}">オンラインで参加する</a></div>
</div>
<ul class="notes">
<li>月額のみ、クレジットカードでのお支払いです（税込）。</li>
<li>解約はいつでも。解約した月の末日まで参加でき、日割りの返金はありません。</li>
<li>棚を手放したときは、{o:,}円の区分に切り替えてそのまま続けられます。</li>
</ul>
</div></section>

<section id="join" style="background:var(--paper-2)"><div class="wide">
<h2 class="sec-h rv"><small>JOIN</small>5分で、本棚に並びます</h2>
<ol class="steps">
<li class="rv"><h3>区分を選んで、申込む</h3><p>名前・メールアドレス・屋号・お店の名前を入力して、カードを登録します。</p></li>
<li class="rv"><h3>届いたメールから、Slackに入る</h3><p>お支払いの完了画面とメールに、Slackの招待リンクがあります。</p></li>
<li class="rv"><h3>自己紹介の部屋に、ひとこと</h3><p>屋号と、いま（または以前）のお店と、好きな本を一冊。それで、あなたの一冊がこの本棚に並びます。</p></li>
</ol>
</div></section>

<section id="faq"><div class="inner">
<h2 class="sec-h rv"><small>FAQ</small>よくある質問</h2>
<details><summary>「シェア型書店」に決まった定義はありますか</summary><p>ここでは、ひとつのお店の棚を区切って、複数の人がそれぞれ本を選んで売っている形の本屋をそう呼んでいます。「一箱本屋」「棚貸し本屋」「共同書店」など呼び方はさまざまで、どれでも構いません。</p></details>
<details><summary>棚を借りていることは、どうやって確認しますか</summary><p>申込のときに書いてもらったお店の名前を見るだけで、証明は求めません。</p></details>
<details><summary>お店の側（オーナー）も参加できますか</summary><p>できます。棚主の区分でご参加ください。お店の空き棚や募集の案内も、ここで出せます。</p></details>
<details><summary>Slackを使ったことがありません</summary><p>招待リンクを開くと、名前とパスワードを決めるだけで入れます。スマホのアプリもあります。</p></details>
<details><summary>やめたいときは</summary><p>お客様ページからいつでも解約できます。その月の末日まで参加でき、翌月から請求が止まります。</p></details>
</div></section>

<section class="close"><div class="inner">
<h2 class="sec-h rv"><small>LAST</small>あなたの一冊を、この本棚に。</h2>
<p class="rv">どこの店の棚主でも、元・棚主でも。本を選んで人に手渡してきた人なら、もう仲間です。</p>
<div class="cta rv" style="display:flex;gap:12px;flex-wrap:wrap"><a class="btn" href="{e(LINK['pay_500'])}">棚主として参加する<span>月{t:,}円</span></a><a class="btn" href="{e(LINK['pay_980'])}">オンラインで参加する<span>月{o:,}円</span></a></div>
</div></section>

<footer class="ft"><div class="wide">
<span>運営　合同会社拵える（シェア型書店 工夫舎ブックアパートメント）</span>
<span><a href="legal.html">特定商取引法に基づく表記・規約</a></span>
</div></footer>
</main>

<script>
(function(){{
 var hero=document.querySelector('.hero');requestAnimationFrame(function(){{requestAnimationFrame(function(){{hero.classList.add('in')}})}});
 var els=document.querySelectorAll('.rv');
 var io=new IntersectionObserver(function(es){{es.forEach(function(en){{if(en.isIntersecting){{en.target.classList.add('in');io.unobserve(en.target)}}}})}},{{rootMargin:'0px 0px -8% 0px',threshold:.08}});
 els.forEach(function(x){{io.observe(x)}});
 // 背表紙を順に置く
 var books=document.querySelector('.books');
 if(books){{books.querySelectorAll('.spine').forEach(function(s,i){{s.style.transitionDelay=(i*40)+'ms'}})}}
 // 目次の現在地
 var links=document.querySelectorAll('.idx a'),secs=[];
 links.forEach(function(a){{var s=document.querySelector(a.getAttribute('href'));if(s)secs.push([s,a])}});
 var io2=new IntersectionObserver(function(es){{es.forEach(function(en){{if(en.isIntersecting){{links.forEach(function(a){{a.classList.remove('on')}});
   secs.forEach(function(p){{if(p[0]===en.target)p[1].classList.add('on')}})}}}})}},{{rootMargin:'-40% 0px -50% 0px'}});
 secs.forEach(function(p){{io2.observe(p[0])}});
}})();
</script>
</body>
</html>
"""
open(os.path.join(HERE, "index.html"), "w", encoding="utf-8").write(html)
print("wrote index.html (v2)")
