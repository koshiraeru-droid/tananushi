# -*- coding: utf-8 -*-
"""手描き風SVG部品（2色刷り：黒インク＋青インク）"""
BLUE = "#F26B3A"; INK = "#22347A"; RED = "#F26B3A"

def mark(w=160, cls=""):
    """ロゴマーク：背表紙の列、1冊が人。黒版＋青版（版ズレ 1.5px）"""
    return f'''<svg class="{cls}" width="{w}" height="{int(w*0.66)}" viewBox="0 0 200 132" aria-hidden="true">
<g fill="{INK}">
 <rect x="6" y="58" width="24" height="68" rx="2" transform="rotate(-1.5 18 92)"/>
 <rect x="70" y="72" width="20" height="54" rx="2" transform="rotate(1 80 99)"/>
 <rect x="170" y="66" width="24" height="60" rx="2" transform="rotate(-1 182 96)"/>
</g>
<g fill="{BLUE}" transform="translate(1.5 1.5)" style="mix-blend-mode:multiply">
 <rect x="34" y="34" width="30" height="92" rx="2" transform="rotate(.8 49 80)"/>
 <rect x="98" y="48" width="26" height="78" rx="2" transform="rotate(-.6 111 87)"/>
 <g transform="rotate(-9 148 96)"><rect x="134" y="56" width="28" height="70" rx="2"/><circle cx="148" cy="38" r="13"/></g>
</g>
<path d="M2 127.5 Q100 125.5 198 127.5" stroke="{INK}" stroke-width="2.2" fill="none" stroke-linecap="round"/>
</svg>'''

def stamp(size=120, color=RED):
    """丸い判子：上の弧に英字、下の弧に和文（どちらも正立で読める）"""
    return f'''<svg width="{size}" height="{size}" viewBox="0 0 120 120" aria-hidden="true" class="hanko">
<defs><path id="hk-top" d="M18,60 a42,42 0 0,1 84,0"/><path id="hk-bot" d="M14,60 a46,46 0 0,0 92,0"/></defs>
<g fill="none" stroke="{color}" stroke-width="2.6"><circle cx="60" cy="60" r="55" stroke-dasharray="3 1.2 6 .8 9 1"/><circle cx="60" cy="60" r="34" stroke-width="1.4"/></g>
<text font-family="'Cormorant Garamond',serif" font-weight="600" font-size="11.5" letter-spacing="2.2" fill="{color}" text-anchor="middle"><textPath href="#hk-top" startOffset="50%">TINY BOOKSHOPS</textPath></text>
<text font-family="'Shippori Mincho B1','Shippori Mincho',serif" font-size="10.5" letter-spacing="2" fill="{color}" text-anchor="middle"><textPath href="#hk-bot" startOffset="50%">ちいさな本屋さん</textPath></text>
<g transform="translate(34 41) scale(.26)" fill="{color}">
 <rect x="6" y="58" width="24" height="68" rx="2"/><rect x="34" y="34" width="30" height="92" rx="2"/><rect x="70" y="72" width="20" height="54" rx="2"/><rect x="98" y="48" width="26" height="78" rx="2"/><g transform="rotate(-9 148 96)"><rect x="134" y="56" width="28" height="70" rx="2"/><circle cx="148" cy="38" r="13"/></g><rect x="170" y="66" width="24" height="60" rx="2"/>
</g>
<circle cx="18" cy="60" r="1.4" fill="{color}"/><circle cx="102" cy="60" r="1.4" fill="{color}"/>
</svg>'''

def shop(w=260):
    """店先：スカラップのひさし・看板「本」・窓の中に本・戸口・小さな鉢植え"""
    st = f'fill="none" stroke="{INK}" stroke-width="2.4" stroke-linecap="round" stroke-linejoin="round"'
    return f'''<svg width="{w}" height="{int(w*0.8)}" viewBox="0 0 260 208" aria-hidden="true" class="ill">
<g fill="{BLUE}" style="mix-blend-mode:multiply" transform="translate(1.5 1.5)">
 <path d="M44 66 L64 66 L62 92 Q53 100 44 92 Z M86 66 L106 66 L104 92 Q95 100 86 92 Z M128 66 L148 66 L146 92 Q137 100 128 92 Z M170 66 L190 66 L188 92 Q179 100 170 92 Z M212 66 L226 66 L224 92 Q218 98 212 92 Z"/>
 <rect x="86" y="120" width="14" height="30"/><rect x="118" y="112" width="10" height="38"/>
 <rect x="112" y="30" width="36" height="26" opacity=".12"/>
</g>
<g {st}>
 <path d="M18 196 Q130 192 242 196"/>
 <path d="M40 196 L41 94 M220 196 L219 94"/>
 <path d="M28 66 Q130 60 232 66"/>
 <path d="M44 66 L44 92 Q53 100 62 92 L64 66 M64 66 L64 92 Q75 100 86 92 L86 66 M86 66 L86 92 Q95 100 104 92 L106 66 M106 66 L106 92 Q117 100 128 92 L128 66 M128 66 L128 92 Q137 100 146 92 L148 66 M148 66 L148 92 Q159 100 170 92 L170 66 M170 66 L170 92 Q179 100 188 92 L190 66 M190 66 L190 92 Q201 100 212 92 L212 66 M212 66 L212 92 Q218 98 224 92 L226 66"/>
 <path d="M152 196 L152 118 Q176 112 198 118 L198 196"/>
 <path d="M189 158 a1.5 1.5 0 1 0 .1 0"/>
 <path d="M58 170 L58 112 Q96 106 130 112 L130 170 Z"/>
 <path d="M58 150 Q94 146 130 150"/>
 <path d="M66 148 L66 126 L78 125 L78 148 M86 148 L86 120 L100 119 L100 148 M106 148 L106 128 L116 126 L116 148 M118 148 L118 112 L128 111 L128 148"/>
 <path d="M222 196 L222 180 Q232 176 242 180 L242 196 M232 180 Q228 166 236 158 M232 180 Q238 170 230 160"/>
</g>
<g class="sign"><path d="M112 30 L148 30 L148 56 L112 56 Z M120 30 L120 24 M140 30 L140 24" {st}/><text x="130" y="49" text-anchor="middle" font-family="'Shippori Mincho B1','Shippori Mincho',serif" font-size="19" fill="{INK}">本</text></g>
</svg>'''

def hands(w=200):
    """背表紙くん：一冊の本が人になって、もう一冊を差し出している"""
    st = f'fill="none" stroke="{INK}" stroke-width="2.4" stroke-linecap="round" stroke-linejoin="round"'
    return f'''<svg width="{w}" height="{int(w*0.75)}" viewBox="0 0 200 150" aria-hidden="true" class="ill">
<g transform="rotate(-6 70 90)">
 <rect x="46" y="48" width="44" height="86" rx="3" fill="{BLUE}" style="mix-blend-mode:multiply" transform="translate(1.5 1.5)"/>
 <rect x="46" y="48" width="44" height="86" rx="3" {st}/>
 <path d="M54 60 L54 122" stroke="#fff" stroke-width="1.6" fill="none" stroke-linecap="round"/>
 <circle cx="68" cy="34" r="13" fill="{BLUE}" style="mix-blend-mode:multiply" transform="translate(1.5 1.5)"/>
 <circle cx="68" cy="34" r="13" {st}/>
 <path d="M62 32 a1.6 1.6 0 1 0 .1 0 M74 32 a1.6 1.6 0 1 0 .1 0 M63 40 Q68 44 73 40" stroke="#fff" stroke-width="1.8" fill="none" stroke-linecap="round"/>
</g>
<g {st}>
 <path d="M58 134 L54 146 M80 134 L84 146 M50 146 L60 146 M78 146 L90 146"/>
 <path d="M46 70 Q30 86 36 104"/>
 <path d="M90 66 Q116 60 134 72"/>
</g>
<g transform="rotate(14 150 80)">
 <rect x="128" y="62" width="34" height="46" rx="2" fill="{INK}" opacity=".9"/>
 <path d="M134 68 L134 102" stroke="#fff" stroke-width="1.4"/>
</g>
<path d="M4 140 Q100 136 196 140" stroke="{INK}" stroke-width="2" fill="none" stroke-linecap="round" opacity=".5"/>
</svg>'''

def shiori(w=54, color=BLUE):
    return f'''<svg width="{w}" height="{int(w*2.9)}" viewBox="0 0 54 156" aria-hidden="true" class="shiori">
<path d="M6 0 H48 V130 L27 116 L6 130 Z" fill="{color}" style="mix-blend-mode:multiply"/>
<path d="M27 118 Q29 136 24 152 M27 118 Q31 134 33 150 M27 118 Q24 134 19 148" stroke="{INK}" stroke-width="1.6" fill="none" stroke-linecap="round"/>
<circle cx="27" cy="14" r="3" fill="#fff"/>
</svg>'''

def scissors():
    return f'''<svg width="20" height="20" viewBox="0 0 20 20" aria-hidden="true"><g fill="none" stroke="{INK}" stroke-width="1.4" stroke-linecap="round"><circle cx="5" cy="14" r="3"/><circle cx="5" cy="6" r="3"/><path d="M7.5 12.5 L18 4 M7.5 7.5 L18 16"/></g></svg>'''

def pin(color=RED):
    return f'''<svg class="pin" width="22" height="22" viewBox="0 0 22 22" aria-hidden="true"><circle cx="11" cy="11" r="8" fill="{color}"/><circle cx="8.5" cy="8.5" r="2.4" fill="#fff" opacity=".8"/></svg>'''

def maru(n, color=BLUE):
    return f'''<svg width="40" height="40" viewBox="0 0 40 40" aria-hidden="true" class="maru"><circle cx="20" cy="20" r="17" fill="none" stroke="{color}" stroke-width="2" stroke-dasharray="40 1.5 20 1 30"/><text x="20" y="27" text-anchor="middle" font-family="'Cormorant Garamond',serif" font-weight="600" font-size="22" fill="{color}">{n}</text></svg>'''
