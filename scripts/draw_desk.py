"""Render the day, dusk and motion-free versions of the profile illustration."""
from pathlib import Path
from random import Random

OUT = Path(__file__).resolve().parents[1] / "assets/studio"


def draw(day=False, motion=True):
    rng = Random(42)
    sky, mid, low, water, ink, sub, windows, far, near, sun = (
        ("#83d5ed","#ffe5bc","#ffb38e","#649dbe","#112945","#224661","#ffe9a3","#9b8ba2","#405d81","#fff6c4")
        if day else
        ("#11162f","#514680","#ed879b","#312d61","#fff3db","#bdeaf3","#ffca82","#655381","#25234d","#ffe3a1")
    )
    parts = []
    put = parts.append
    put(f"""<svg xmlns="http://www.w3.org/2000/svg" width="1080" height="368" viewBox="0 0 1080 368" role="img">
<title>Vivek Patel · IT support and networking</title>
<defs>
 <clipPath id="frame"><rect width="1080" height="368" rx="26"/></clipPath>
 <linearGradient id="sky" x2="0" y2="1"><stop stop-color="{sky}"/><stop offset=".63" stop-color="{mid}"/><stop offset="1" stop-color="{low}"/></linearGradient>
 <linearGradient id="wood" x2="0" y2="1"><stop stop-color="#bd726b"/><stop offset=".16" stop-color="#744363"/><stop offset="1" stop-color="#292346"/></linearGradient>
 <linearGradient id="screen" x2="1" y2="1"><stop stop-color="#234963"/><stop offset="1" stop-color="#0b182e"/></linearGradient>
 <radialGradient id="light"><stop stop-color="#ffe4a4" stop-opacity=".48"/><stop offset="1" stop-color="#ffaf94" stop-opacity="0"/></radialGradient>
 <pattern id="keys" width="13" height="8" patternUnits="userSpaceOnUse"><rect width="11" height="5" rx="1" fill="#928eaf"/></pattern>
</defs>""")
    if motion:
        put("""<style>@media(prefers-reduced-motion:no-preference){
        .boat{animation:sail 4.8s ease-out both} @keyframes sail{from{transform:translateX(-100px)}}
        .beacon{animation:signal 4.8s steps(1,end) both}
        @keyframes signal{
            0%,8.333%,16.667%,25%,50%,58.333%,75%,91.667%{opacity:1}
            4.167%,12.5%,20.833%,37.5%,54.167%,70.833%,87.5%,95.833%,100%{opacity:.1}}
        .vapor{animation:rise 2.3s ease-out 2} @keyframes rise{0%{opacity:0;transform:translateY(8px)}45%{opacity:.8}100%{opacity:0;transform:translateY(-12px)}}
        .packet{animation:flow 1.45s linear 3} @keyframes flow{to{stroke-dashoffset:-108}}
        .glint{animation:shine 2s ease-in-out 2} @keyframes shine{50%{opacity:.12}}
        .cloud{animation:drift 4.8s ease-out} @keyframes drift{from{transform:translateX(-28px)}}
        }</style>""")
    put(f'<g clip-path="url(#frame)"><rect width="1080" height="280" fill="url(#sky)"/>')
    if not day:
        for _ in range(56):
            x,y=rng.randrange(1080),rng.randrange(154)
            if x>470 or y<38:
                put(f'<circle cx="{x}" cy="{y}" r="{rng.choice([1,1,1.7])}" fill="#e4edff" opacity=".7"/>')
    put(f"""<circle cx="556" cy="105" r="128" fill="url(#light)"/>
<circle cx="556" cy="105" r="41" fill="{sun}"/>
<g class="cloud" fill="{low}" opacity=".68"><path d="M390 127h173q-8-9-44-9-21-23-61-3-38-3-68 12M725 48h227q-32-11-86-10-28-23-70-2-50 2-71 12"/></g>
<g stroke="{sub}" stroke-width="2.4" stroke-linecap="round" fill="none"><path d="M456 71q7-3 12 3 4-9 12-9m-43 21q5-2 9 2 2-6 8-7"/></g>
<rect y="252" width="1080" height="116" fill="{water}"/>""")
    for layer,color in enumerate((far,near)):
        x=-5
        while x<1080:
            width=rng.randint(17,44)
            y=252-rng.randint(22,65 if layer==0 else 47)-int(45*max(0,1-abs(x-487)/120))
            put(f'<path fill="{color}" d="M{x} 253V{y}h{width+1}V253Z"/>')
            if layer:
                ls=[]
                for j in range(x+5,x+width-3,8):
                    for k in range(y+6,248,10):
                        if rng.random()<.32:
                            ls.append(f'M{j} {k}h4')
                if ls:
                    put(f'<path d="{"".join(ls)}" stroke="{windows}" opacity=".78" stroke-width="4"/>')
            x+=width
    put(f"""<path fill="{near}" d="M467 250l7-97 10-8 3-46 3 46 9 8 7 97Z"/><path fill="{mid}" d="M474 154l10 6-9 80Z"/>
<path stroke="{near}" stroke-width="4" d="M0 208l363 18M81 223v-47m9 47v-47m-9 7h9m162 46v-39m8 39v-39m-8 5h8"/>
<path d="M0 205Q56 205 85 178Q171 244 256 192Q300 220 357 223" fill="none" stroke="{near}" stroke-width="2"/>""")
    for _ in range(52):
        x,y=rng.randrange(580),rng.randrange(255,365)
        put(f'<path stroke="{sun if 496<x<587 else sub}" opacity=".36" stroke-width="2" d="M{x} {y}h{rng.randrange(7,46)}"/>')
    put(f"""<g class="boat"><path stroke="#232344" stroke-width="3" d="M282 275v-10"/>
<g class="beacon"><circle cx="282" cy="265" r="13" fill="#ffba50" opacity=".32"/><circle cx="282" cy="265" r="5" fill="#fff6a6"/></g><path fill="#151e37" d="M243 296h109l-17 12h-81Z"/><path fill="#ffe7bf" d="M258 295v-11h15v-9h39l11 9h11l5 11Z"/><path stroke="#374464" stroke-width="5" stroke-dasharray="7 3" d="M264 290h66m-51-10h30"/><path d="M243 307h-86m98 6h-50" stroke="#f4c3a4" stroke-width="2"/></g>
<g fill="{ink}" font-family="system-ui, sans-serif"><text x="45" y="103" font-size="69" font-weight="730" letter-spacing="-3">Vivek Patel</text><text x="49" y="151" font-size="30" font-weight="500">IT support &amp; networking</text></g>
<path fill="#16182c" d="M0 337h1080v31H0Z"/><path fill="#15192f" d="M1018 0h14v315h-14zM653 0h10v286h-10z"/>
<path fill="url(#wood)" d="M530 282H1080V368H401Z"/><path d="M530 282H1080" stroke="#ffc391" stroke-width="3"/>
<g fill="#151629"><ellipse cx="795" cy="311" rx="151" ry="13"/><path d="M773 229h48l6 66 35 4v8H729v-8l36-4Z"/></g>
<rect x="651" y="81" width="298" height="179" rx="14" fill="#121427" stroke="#737798" stroke-width="3"/>
<rect x="662" y="92" width="276" height="150" rx="6" fill="url(#screen)"/>
<g fill="#7de6d5"><circle cx="678" cy="107" r="4"/><circle cx="691" cy="107" r="4" fill="#ffbf76"/><circle cx="704" cy="107" r="4" fill="#fc8b99"/></g>
<path d="M706 172h49q13 0 13-13v-9q0-11 14-11h108M706 172h49q13 0 13 13v9q0 11 14 11h108" fill="none" stroke="#476984" stroke-width="4"/>
<path class="packet" d="M706 172h49q13 0 13-13v-9q0-11 14-11h108M706 172h49q13 0 13 13v9q0 11 14 11h108" fill="none" stroke="#92f6e1" stroke-width="4" stroke-dasharray="10 44"/>
<g stroke="#a1f6ed" fill="#122538" stroke-width="3"><rect x="681" y="152" width="43" height="40" rx="7"/><path d="M692 164l8 8-8 8m10 0h12"/><rect x="865" y="123" width="52" height="32" rx="6" stroke="#ffad89"/><rect x="865" y="189" width="52" height="32" rx="6"/></g>
<path d="M884 133l13 13m0-13-13 13" stroke="#ffad89" stroke-width="4"/><path d="M881 204l8 7 12-14" fill="none" stroke="#88f9d2" stroke-width="4"/>
<circle class="glint" cx="799" cy="251" r="2.6" fill="#bcfff3"/>
<path fill="#13132a" d="M711 316h176l34 36H676Z"/><path fill="url(#keys)" d="M715 319h171l23 27H689Z"/>
<ellipse cx="598" cy="312" rx="51" ry="9" fill="#301f38"/><path d="M621 260q39-6 26 20-5 10-25 9" stroke="#ffb588" stroke-width="9" fill="none"/>
<path fill="#eb855d" d="M565 252h65l-6 49q-1 13-26 13t-27-13Z"/><ellipse cx="598" cy="252" rx="33" ry="8" fill="#ffdaae"/><ellipse cx="598" cy="253" rx="28" ry="5" fill="#452a35"/>
<path class="vapor" d="M590 235c16-20-16-18 1-43m16 40c14-16-10-16 5-33" fill="none" stroke="#fff3de" stroke-linecap="round" stroke-width="4" opacity=".55"/>
<g fill="#429687"><path d="M1011 257Q944 228 961 176q50 16 50 81M1012 261q-4-64 65-80-3 62-65 80"/><path fill="#82c6a2" d="M1011 247q-40-57 2-110 29 59-2 110"/><path fill="#266663" d="M1010 268q-12-41-69-47 6 41 69 47m5 0q17-41 79-34-16 34-79 34"/></g>
<path fill="#dd8a77" d="M971 253h84l-13 57h-58Z"/><rect x="968" y="249" width="90" height="12" rx="4" fill="#ffc6a5"/>
</g></svg>""")
    return "\n".join(parts)+"\n"


def crossing(arrival=False, motion=True):
    """Reuse the harbor without the foreground desk or profile text."""
    scene = draw(motion=motion).split('<g fill="#fff3db" font-family=')[0]
    scene = scene.replace('1080" height="368"', '680" height="333"').replace('0 0 1080 368', '0 0 680 333')
    scene = scene.replace('Vivek Patel · IT support and networking', 'Last ferry')
    if arrival:
        if motion:
            scene += """<style>@media(prefers-reduced-motion:no-preference){
        .burst{animation:bloom 1.55s ease-out both;transform-origin:center;transform-box:fill-box}
        @keyframes bloom{0%{transform:scale(.04);opacity:0}25%{opacity:1}100%{transform:scale(1);opacity:.45}}
        }</style>"""
        for x,y,r,color,delay in [(95,109,49,"#ffb581",0),(323,93,74,"#89fff2",.5),(189,66,57,"#ffe6a2",1.2)]:
            scene += f'<g transform="translate({x} {y})"><g class="burst" style="animation-delay:{delay}s" stroke="{color}" stroke-width="3" stroke-linecap="round">'
            for angle in range(0,360,20):
                scene += f'<path transform="rotate({angle})" d="M0 {r//3}V{r-11}m0 9v2"/>'
            scene += '</g></g>'
    else:
        scene += '<text x="40" y="105" font-family="system-ui, sans-serif" font-weight="700" font-size="56" fill="#fff3db">Pier 3</text>'
    return scene + "</g></svg>"


if __name__ == "__main__":
    for name in ("crossing","arrival"):
        (OUT/f"{name}.svg").write_text(crossing(name=="arrival"), encoding="utf-8")
        (OUT/f"{name}-still.svg").write_text(crossing(name=="arrival", False), encoding="utf-8")
    for suffix,day,motion in [("",False,True),("-day",True,True),("-still",False,False)]:
        (OUT/f"console{suffix}.svg").write_text(draw(day,motion),encoding="utf-8")
