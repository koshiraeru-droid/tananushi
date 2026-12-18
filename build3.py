# -*- coding: utf-8 -*-
"""v4（紙の上の、ちいさな本屋さん）。python3 build3.py → index.html（v4.css）。名前・リンク・料金は build.py から"""
import os, importlib.util, html as _h, random
HERE = os.path.dirname(os.path.abspath(__file__))
spec = importlib.util.spec_from_file_location("b", os.path.join(HERE, "build.py"))
B = importlib.util.module_from_spec(spec); spec.loader.exec_module(B)
import art
SITE, LINK, PRICE = B.SITE, B.LINK, B.PRICE
e = lambda s: _h.escape(s, quote=True)

SPINES = [("工夫舎ブックアパートメント", "山口・宇部", "b1", "wide tall")]
CLUBS = [
    ("ZINE部", "自分の棚に置く一冊を、つくる。刷るところまで一緒に。", "まず表紙から"),
    ("詩歌部", "短歌・俳句・詩。月にひとつ出して、読みあう。", "三十一文字でいい"),
    ("読書会部", "Zoomの部屋で、月に一冊。選ぶのは持ち回り。", "読めてなくても可"),
    ("note部", "棚のこと、本のことを書く。書いたら貼る。", "短くていい"),
    ("選書部", "テーマをひとつ決めて、全国の棚から一冊ずつ。", "次のテーマ募集中"),
    ("出店部", "文藝市庭などのブックイベントに、一緒に出る。", "次は2月、宇部"),
]
EMPTY_NOTES = ["あなた？", "", "ここ空いてます", "", "", "次はだれ？", "", "", "空き", "", ""]

def spines():
    out = []
    for i, (n, s, c, shape) in enumerate(SPINES, 1):
        out.append(f'<div class="spine {c} {shape}" title="{e(n)}"><span class="no">{i}</span><span class="t">{e(n)}</span><span class="s">{e(s)}</span></div>')
    shapes = ["", "tall", "", "short", "", "tall", "", "short", "", "tall", ""]
    for i, sh in enumerate(shapes):
        t = EMPTY_NOTES[i] if i < len(EMPTY_NOTES) else ""
        out.append(f'<div class="spine empty {sh}"><span class="t">{e(t)}</span><span class="s"></span></div>')
    out.append('<div class="spine you tall"><span class="t">あなたの一冊</span><span class="s">申込むと並びます</span></div>')
    return "".join(out)

board = '<svg viewBox="0 0 1200 14" preserveAspectRatio="none"><path d="M0 4 Q300 2 600 4 T1200 4" stroke="#1B1B1B" stroke-width="2.4" fill="none"/><path d="M4 11 Q300 9 600 11 T1196 11" stroke="#2446B8" stroke-width="1.6" fill="none" opacity=".6"/></svg>'

import json
SHOPS = json.load(open(os.path.join(HERE, "data", "shops.json"), encoding="utf-8"))
def ticker():
    items = "".join(f'<span>{e(x["name"])}<i>{e(x["pref"].replace("県","").replace("府","").replace("都","").replace("北海道","北海道"))}</i></span>' for x in SHOPS)
    return f'<div class="ticker rv"><span class="lab">全国のシェア型書店 {len(SHOPS)}店（2026年10月時点）</span><div class="lane">{items}{items}</div></div>'
def circ(txt):
    return f'<span class="circ">{txt}<svg viewBox="0 0 120 50" preserveAspectRatio="none"><path d="M18 28 C10 8 56 0 86 5 C116 10 120 30 102 40 C82 50 22 48 10 36 C2 26 22 8 52 6"/></svg></span>'
t, o = PRICE["tenant"], PRICE["online"]
html = f"""<!doctype html>
<html lang="ja">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{e(SITE['name'])}｜シェア型書店の棚主がつながる、オンラインの本棚</title>
<meta name="description" content="シェア型書店に棚を借りている人、借りていた人、これから借りたい人。ひとりひとりが、ちいさな本屋さん。全国の棚主がつながるオンラインの本棚です。">
<meta name="claude:search" content="シェア型書店の棚主がつながるオンラインコミュニティ「ちいさな本屋さん」の案内ページ v5。生成りの紙に紺と橙の2色刷り。全国158店の店名が流れる帯、判子を押す動き、揺れる値札、うなずく短冊。手描きの店先イラスト、判子、紙の短冊の本棚、画鋲で留めた部活ポスター、値札の料金、入会のしおり、奥付。右端は辞書のツメ。">
<meta name="robots" content="noindex, nofollow">
<link rel="icon" href="favicon.svg" type="image/svg+xml">
<link rel="preconnect" href="https://fonts.googleapis.com">
<link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link href="https://fonts.googleapis.com/css2?family=Shippori+Mincho+B1:wght@400;500;600&family=Zen+Kaku+Gothic+New:wght@400;500&family=Cormorant+Garamond:wght@500;600&family=Klee+One:wght@400;600&display=swap" rel="stylesheet">
<link rel="stylesheet" href="v5.css">
</head>
<body>
<svg width="0" height="0" style="position:absolute" aria-hidden="true"><defs>
<filter id="rough1" x="-5%" y="-5%" width="110%" height="110%"><feTurbulence type="fractalNoise" baseFrequency=".018" numOctaves="2" seed="3" result="n"/><feDisplacementMap in="SourceGraphic" in2="n" scale="2.4" xChannelSelector="R" yChannelSelector="G"/></filter>
<filter id="rough2" x="-8%" y="-8%" width="116%" height="116%"><feTurbulence type="fractalNoise" baseFrequency=".03" numOctaves="3" seed="7" result="n"/><feDisplacementMap in="SourceGraphic" in2="n" scale="4.5" xChannelSelector="R" yChannelSelector="G" result="d"/><feTurbulence type="fractalNoise" baseFrequency=".9" numOctaves="2" seed="11" result="g"/><feColorMatrix in="g" type="matrix" values="0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 1.6 -.35" result="m"/><feComposite in="d" in2="m" operator="out" result="o"/><feGaussianBlur in="o" stdDeviation=".25"/></filter>
<filter id="ink" x="-2%" y="-2%" width="104%" height="104%"><feTurbulence type="fractalNoise" baseFrequency=".8" numOctaves="2" seed="5" result="g"/><feColorMatrix in="g" type="matrix" values="0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 1.5 -.3" result="m"/><feComposite in="SourceGraphic" in2="m" operator="out"/></filter>
<filter id="wobble" x="-10%" y="-10%" width="120%" height="120%"><feTurbulence type="fractalNoise" baseFrequency=".05" numOctaves="2" seed="2" result="n"/><feDisplacementMap in="SourceGraphic" in2="n" scale="3" xChannelSelector="R" yChannelSelector="G"/></filter>
</defs></svg>
<div class="tombo tl"></div><div class="tombo tr"></div><div class="tombo bl"></div><div class="tombo br"></div>
<div class="hd"><a class="brand" href="/">{art.mark(44)}<span>{e(SITE['name'])}<small>{e(SITE['en'])}</small></span></a><a class="hd-cta" href="#plans">→ 参加する</a></div>
<nav class="idx" aria-label="目次">
<a href="#top">トップ</a>
<a href="#shelf">本棚</a>
<a href="#tale" class="sp-hide">はじめに</a>
<a href="#what" class="sp-hide">できること</a>
<a href="#clubs">部活</a>
<a href="#plans">料金</a>
<a href="#join">参加</a>
</nav>
<a class="fab" href="#plans">本棚に<br>並ぶ</a>

<main>
<section class="hero" id="top">
<div class="wide">
<div class="hero-t">
<h1><span class="ch riso" data-t="ち" style="animation-delay:0.15s;--r:-2deg">ち</span><span class="ch riso" data-t="い" style="animation-delay:0.24s;--r:1.5deg">い</span><span class="ch riso" data-t="さ" style="animation-delay:0.33s;--r:-1deg">さ</span><span class="ch riso" data-t="な" style="animation-delay:0.42s;--r:2deg">な</span><br><span class="ch riso" data-t="本" style="animation-delay:0.51s;--r:-1.5deg">本</span><span class="ch riso" data-t="屋" style="animation-delay:0.60s;--r:1deg">屋</span><span class="ch riso" data-t="さ" style="animation-delay:0.69s;--r:-2deg">さ</span><span class="ch riso" data-t="ん" style="animation-delay:0.78s;--r:1.5deg">ん</span><span class="en">{e(SITE['en'])}</span></h1>
<p class="lead">シェア型書店に棚を借りている人、借りていた人、これから借りたい人。<br>ひとりひとりが、<span class="mk">ちいさな本屋さん</span>。<br>その人たちが、お店と地域をこえて並ぶ、ひとつの本棚です。</p>
<p class="note">＊棚を借りた日から、あなたは本屋さん。</p>
<div class="cta">
<a class="btn main" href="{e(LINK['pay_500'])}">棚主として参加する<span>いま棚を借りている方　月{t:,}円</span></a>
<a class="btn" href="{e(LINK['pay_980'])}">オンラインで参加する<span>以前借りていた方・これからの方　月{o:,}円</span></a>
</div>
</div>
<div class="hero-art">{art.shiori(46)}{art.shop(440)}{art.stamp(128)}</div>
</div>
<div class="shelf" id="shelf">
<div class="shelf-head"><h2>みんなの本棚</h2><p class="note">一冊が、ひとり。参加した人の短冊が並んでいきます</p></div>
<div class="books rv">{spines()}</div>
<div class="board">{board}</div>
<div class="shelf-foot"><span>← 横にスクロール →</span><span>{len(SPINES)}人が並んでいます（はじまったばかり）</span></div>
</div>
{ticker()}
</section>

<section class="tale rv" id="tale"><div class="wide">
<div class="big" aria-hidden="true">本を選ぶ人は、もう本屋さん。</div>
<div>
<p class="line rv">棚をひとつ借りて、本を選んで、</p>
<p class="line rv">誰かに手渡している。</p>
<p class="line rv">それはもう、<br>{circ("ちいさな本屋さん")}です。</p>
<p class="soft rv">シェア型書店は全国に<span class="mk">150店をこえました</span>。けれど、そのつながりはお店の中で閉じていて、隣の県の棚主が何を選んでいるかは分かりません。棚を手放したあとは、もっと見えなくなる。</p>
<p class="soft rv">ここは、その人たちをひとつの本棚に並べなおす場所。いま棚がある人は安く、棚はないけれど続けたい人も入れます。一度どこかのシェア型書店と関わった人は、ずっとここにいられます。</p>
</div>
<div class="side rv">{art.hands(380)}<p class="note">＊この一冊、どこの棚から来たんだろう</p></div>
</div></section>

<section id="what"><div class="inner">
<h2 class="sec-h rv"><small>WHAT</small>参加すると、こうなります</h2>
<ul class="notebook">
<li class="rv">{art.maru(1)}<h3>Slackで、全国の棚主と話せる</h3><p>本のこと、棚のこと、つくっているもののこと。地域ごと・テーマごとの部屋で、いつでも。</p></li>
<li class="rv">{art.maru(2)}<h3>月に一度、オンラインの定例会</h3><p>顔を見て話す時間。遠くの棚主が、何を選んでどう並べているかを聞けます。</p></li>
<li class="rv">{art.maru(3)}<h3>いつでも使えるZoomの部屋</h3><p>参加者ならだれでも開ける部屋をひとつ置いてあります。読書会でも、つくる会でも。</p></li>
<li class="rv">{art.maru(4)}<h3>この本棚に、あなたの一冊が並ぶ</h3><p>屋号と、いま（または以前）のお店。全国の棚主の一覧に載ります。</p></li>
<li class="rv">{art.maru(5)}<h3>本のイベントへの出店案内</h3><p>文藝市庭（山口・宇部）をはじめ、各地のブックイベントの出店枠を、参加者に先に案内します。</p></li>
<li class="rv">{art.maru(6)}<h3>部活で、一緒につくる</h3><p>ZINE、詩歌、読書会、note。ひとりで棚に並べてきたものを、ここでは一緒につくれます。</p></li>
</ul>
</div></section>

<section id="clubs"><div class="wide">
<h2 class="sec-h rv"><small>CLUBS</small>部活</h2>
<p class="sec-lead rv">部は参加した人が立てます。最初の6つは、こちらで貼り紙だけ出しておきました。どれも、まだ部員ゼロ。</p>
<div class="clubs">
{''.join(f'<div class="club rv">{art.pin()}<span class="tag">CLUB {i:02d}</span><h3>{e(n)}</h3><p>{e(d)}</p><p class="note">＊{e(m)}</p><div class="st">部員<br>募集中</div></div>' for i,(n, d, m) in enumerate(CLUBS,1))}
</div>
</div></section>

<section id="plans"><div class="wide">
<h2 class="sec-h rv"><small>PLANS</small>料金</h2>
<p class="sec-lead rv">いま棚があるかどうかで、ふたつ。入会金はありません。</p>
<div class="plans">
<div class="plan main rv"><h3>いま、棚を借りている</h3><div class="price">{t:,}<small>円／月</small></div><p>全国のどのシェア型書店でも。申込のときに、お店の名前を教えてください。</p><a class="btn" href="{e(LINK['pay_500'])}">棚主として参加する</a></div>
<div class="plan rv"><h3>以前、借りていた</h3><div class="price">{o:,}<small>円／月</small></div><p>棚は手放したけれど、本を選んで手渡すことは続けたい方。</p><a class="btn" href="{e(LINK['pay_980'])}">オンラインで参加する</a></div>
<div class="plan rv"><h3>これから、借りたい</h3><div class="price">{o:,}<small>円／月</small></div><p>まだ棚はないけれど、棚主たちの中に入ってみたい方。どこの店が空いているかも分かります。</p><a class="btn" href="{e(LINK['pay_980'])}">オンラインで参加する</a></div>
</div>
<ul class="notes">
<li>月額のみ、クレジットカードでのお支払いです（税込）。</li>
<li>解約はいつでも。解約した月の末日まで参加でき、日割りの返金はありません。</li>
<li>棚を手放したときは、{o:,}円の区分に切り替えてそのまま続けられます。</li>
</ul>
</div></section>

<section id="join"><div class="wide">
<h2 class="sec-h rv"><small>JOIN</small>入会のしおり</h2>
<p class="sec-lead rv">5分で、本棚に並びます。</p>
<div class="leaflet rv"><span class="cut">{art.scissors()} キリトリ</span>
<ol class="steps">
<li>{art.maru(1)}<h3>区分を選んで、申込む</h3><p>名前・メールアドレス・屋号・お店の名前を入力して、カードを登録します。</p></li>
<li>{art.maru(2)}<h3>届いたメールから、Slackに入る</h3><p>お支払いの完了画面とメールに、Slackの招待リンクがあります。</p></li>
<li>{art.maru(3)}<h3>自己紹介の部屋に、ひとこと</h3><p>屋号と、いま（または以前）のお店と、好きな本を一冊。それで、あなたの短冊がこの本棚に並びます。</p></li>
</ol>
</div>
</div></section>

<section id="faq"><div class="inner">
<h2 class="sec-h rv"><small>FAQ</small>よくある質問</h2>
<details><summary>「シェア型書店」に決まった定義はありますか</summary><p>ここでは、ひとつのお店の棚を区切って、複数の人がそれぞれ本を選んで売っている形の本屋をそう呼んでいます。「一箱本屋」「棚貸し本屋」「共同書店」など呼び方はさまざまで、どれでも構いません。</p></details>
<details><summary>棚を借りていることは、どうやって確認しますか</summary><p>申込のときに書いてもらったお店の名前を見るだけで、証明は求めません。</p></details>
<details><summary>お店の側（オーナー）も参加できますか</summary><p>できます。棚主の区分でご参加ください。お店の空き棚や募集の案内も、ここで出せます。</p></details>
<details><summary>Slackを使ったことがありません</summary><p>招待リンクを開くと、名前とパスワードを決めるだけで入れます。スマホのアプリもあります。</p></details>
<details><summary>やめたいときは</summary><p>お客様ページからいつでも解約できます。その月の末日まで参加でき、翌月から請求が止まります。</p></details>
</div></section>

<section class="close rv"><div class="wide">
<div>
<h2 class="sec-h rv"><small>LAST</small>あなたの一冊を、この本棚に。</h2>
<p class="rv">どこの店の棚主でも、元・棚主でも。本を選んで人に手渡してきた人なら、もう仲間です。</p>
<div class="cta rv" style="display:flex;gap:12px;flex-wrap:wrap"><a class="btn" href="{e(LINK['pay_500'])}">棚主として参加する<span>月{t:,}円</span></a><a class="btn ghost" href="{e(LINK['pay_980'])}">オンラインで参加する<span>月{o:,}円</span></a></div>
</div>
<div class="rv">{art.stamp(200, '#ffffff')}</div>
</div></section>

<footer class="okuduke"><div class="wide">
{art.mark(72)}
<dl><dt>発行</dt><dd>合同会社拵える（シェア型書店 工夫舎ブックアパートメント／山口県宇部市）</dd><dt>初版</dt><dd>2026年12月</dd><dt>刷</dt><dd><span class="chips"><span><i style="background:#22347A"></i>紺</span><span><i style="background:#F26B3A"></i>橙</span><span><i style="background:#F7F3EA"></i>生成りの紙</span></span></dd></dl>
<a href="legal.html">特定商取引法に基づく表記・規約</a>
</div></footer>
</main>

<script>
(function(){{
 var hero=document.querySelector('.hero');requestAnimationFrame(function(){{requestAnimationFrame(function(){{hero.classList.add('in')}})}});
 var els=document.querySelectorAll('.rv');
 var io=new IntersectionObserver(function(es){{es.forEach(function(en){{if(en.isIntersecting){{en.target.classList.add('in');io.unobserve(en.target)}}}})}},{{rootMargin:'0px 0px -8% 0px',threshold:.08}});
 els.forEach(function(x){{io.observe(x)}});
 var books=document.querySelector('.books');
 if(books){{books.querySelectorAll('.spine').forEach(function(s,i){{s.style.transitionDelay=(i*40)+'ms'}})}}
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
print("wrote index.html (v4)")
