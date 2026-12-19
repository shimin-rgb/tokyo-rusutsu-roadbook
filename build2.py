# -*- coding: utf-8 -*-
import io, html as H
from content import *

def esc(s): return H.escape(s, quote=False)
def gmap(q): return "https://www.google.com/maps/search/?api=1&query=" + H.escape(q.replace(" ", "+"), quote=True)

ICONS = {
"park":'<circle cx="12" cy="12" r="7"/><circle cx="12" cy="12" r="1.6"/><path d="M12 5v14M5 12h14M7 7l10 10M17 7L7 17"/>',
"shop":'<path d="M5 8h14l-1 12H6L5 8z"/><path d="M9 8V6a3 3 0 0 1 6 0v2"/>',
"classic":'<path d="M3 20h18M5 20V10M9 20V10M15 20V10M19 20V10M2 10h20L12 4 2 10z"/>',
"geek":'<rect x="3" y="8" width="18" height="10" rx="3"/><path d="M7 11v4M5 13h4M15.5 12h.01M18 14.5h.01"/>',
"ski":'<path d="M3 19h18M4 16l6-9 4 6 2-3 4 6"/><circle cx="17" cy="5" r="2"/>',
"onsen":'<path d="M4 15h16v2a4 4 0 0 1-4 4H8a4 4 0 0 1-4-4v-2z"/><path d="M8 11c0-2 1.5-2 1.5-4S8 4 8 4M12 11c0-2 1.5-2 1.5-4S12 4 12 4M16 11c0-2 1.5-2 1.5-4S16 4 16 4"/>',
"resort":'<path d="M3 21V7l9-4 9 4v14M3 21h18"/><path d="M9 21v-6h6v6M8 10h1M15 10h1"/>',
"snow":'<path d="M12 2v20M3.5 7l17 10M20.5 7l-17 10M12 6l-2.5-2M12 6l2.5-2M12 18l-2.5 2M12 18l2.5 2"/>',
"xmas":'<path d="M12 3l5 6h-3l4 5h-3l4 5H5l4-5H6l4-5H7l5-6z"/><path d="M12 19v3"/>',
}
def icon(k): return '<svg class="ic" viewBox="0 0 24 24" aria-hidden="true" focusable="false">%s</svg>' % ICONS[k]

CSS = """
:root{
--s1:4px;--s2:8px;--s3:12px;--s4:16px;--s5:24px;--s6:32px;--s7:48px;
--fs-xs:12px;--fs-sm:13px;--fs-base:16px;--fs-md:18px;--fs-lg:22px;--fs-xl:28px;--fs-2xl:34px;
--lh-tight:1.38;--lh:1.75;
--r-sm:3px;--r:6px;--r-lg:10px;
--sh-1:0 1px 2px rgba(20,34,54,.06);--sh-2:0 4px 14px rgba(20,34,54,.09);
--t-fast:120ms;--t:240ms;--t-slow:420ms;--ease:cubic-bezier(.4,0,.2,1);--ease-out:cubic-bezier(0,0,.2,1);
--canvas:#F6F8FB;--paper:#FFFFFF;--ink:#13171C;--g2:#3C434C;--g3:#5E6872;
--line:#D9E1EA;--line-soft:#EBF0F5;
--sky:#15618F;--sky-ink:#0E4A6E;--sky-soft:#E8F1F8;
--berry:#A4121F;--berry-soft:#FBEDEE;
--gold:#8A6420;
--font-zh:"Source Han Sans SC","Noto Sans SC","PingFang SC","Microsoft YaHei",system-ui,sans-serif;
}
*{box-sizing:border-box}
html{-webkit-text-size-adjust:100%}
body{margin:0;background:var(--canvas);color:var(--ink);font-family:var(--font-zh);
 font-size:var(--fs-base);line-height:var(--lh);
 padding-left:env(safe-area-inset-left);padding-right:env(safe-area-inset-right)}
img{max-width:100%;height:auto;display:block}
a{color:var(--sky-ink)}
h1,h2,h3,h4{line-height:var(--lh-tight);margin:0}
p{margin:0 0 var(--s3)}
ul{margin:0;padding-left:1.15em}
li{margin-bottom:var(--s2);line-height:1.72}
:focus-visible{outline:3px solid var(--sky);outline-offset:2px;border-radius:var(--r-sm)}

.wrap{max-width:760px;margin:0 auto;padding:0 var(--s4) var(--s7)}

/* ── 看板概览 ── */
.ov{margin:var(--s6) 0 0}
.ov>h2{font-size:var(--fs-lg)}
.ov-sub{font-size:var(--fs-sm);color:var(--g3);margin:var(--s2) 0 var(--s4);line-height:1.75}
.ov-stay{display:grid;gap:var(--s2);margin-bottom:var(--s3)}
.st{background:var(--paper);border:1px solid var(--line);border-left:3px solid var(--sky);
 border-radius:var(--r);padding:var(--s3) var(--s4)}
.st .hd{display:flex;align-items:baseline;gap:var(--s2);flex-wrap:wrap}
.st .n{font-size:var(--fs-xs);font-weight:700;color:#FFF;background:var(--sky);
 padding:1px var(--s2);border-radius:var(--r-sm);line-height:1.7}
.st .dd{font-size:var(--fs-xs);color:var(--g3)}
.st b{font-size:var(--fs-base)}
.st .ho{display:block;font-size:var(--fs-sm);color:var(--g2);margin-top:var(--s1);line-height:1.7}
.st .no{display:block;font-size:var(--fs-xs);color:var(--g3);line-height:1.75;margin-top:var(--s1)}
.ov-move{list-style:none;padding:0;margin:0 0 var(--s4);display:grid;gap:var(--s1)}
.ov-move li{display:flex;gap:var(--s2);align-items:baseline;flex-wrap:wrap;margin:0;
 font-size:var(--fs-sm);color:var(--g2);line-height:1.7;
 background:var(--sky-soft);border-radius:var(--r);padding:var(--s2) var(--s3)}
.ov-move .md{flex:0 0 auto;font-size:var(--fs-xs);font-weight:700;color:var(--sky-ink)}
.ov-move b{flex:0 0 auto;color:var(--ink)}
.ov-grid{display:grid;grid-template-columns:repeat(2,1fr);gap:var(--s2)}
@media (min-width:600px){.ov-grid{grid-template-columns:repeat(3,1fr)}}
.ov-card{display:block;background:var(--paper);border:1px solid var(--line);border-radius:var(--r-lg);
 overflow:hidden;text-decoration:none;color:inherit;box-shadow:var(--sh-1);
 transition:transform var(--t-fast) var(--ease),border-color var(--t-fast),box-shadow var(--t-fast)}
.ov-card:hover{border-color:var(--sky);transform:translateY(-2px);box-shadow:var(--sh-2)}
.ov-card .im{display:block;background:var(--line-soft)}
.ov-card .im img{width:100%;aspect-ratio:16/10;object-fit:cover}
.ov-card .bd{display:block;padding:var(--s2) var(--s3) var(--s3)}
.ov-card .dd{display:block;font-size:var(--fs-xs);color:var(--g3);letter-spacing:.04em}
.ov-card .th{display:block;font-size:var(--fs-md);font-weight:700;color:var(--ink);margin-top:1px}
.ov-card .tt{display:block;font-size:var(--fs-xs);color:var(--g2);line-height:1.68;margin-top:var(--s1)}
.ov-card .cats{display:flex;gap:4px;margin-top:var(--s2)}
.ov-card .cats i{width:8px;height:8px;border-radius:50%}

/* ── hero ── */
.hero{position:relative;background:var(--paper)}
.hero figure{margin:0;position:relative}
.hero img{width:100%;aspect-ratio:3/2;max-height:68vh;object-fit:cover}
.hero .veil{position:absolute;inset:auto 0 0 0;height:62%;
 background:linear-gradient(180deg,rgba(255,255,255,0) 0%,rgba(255,255,255,.86) 55%,#FFF 100%)}
.hero .ttl{position:absolute;left:0;right:0;bottom:var(--s4);padding:0 var(--s4);text-align:center}
.hero h1{font-size:var(--fs-2xl);letter-spacing:.22em;text-indent:.22em;font-weight:700;color:var(--ink)}
.hero .sub{margin-top:var(--s2);font-size:var(--fs-sm);letter-spacing:.14em;color:var(--g3)}
.lead-box{background:var(--paper);padding:var(--s5) var(--s4) var(--s6);text-align:center}
.lead-box p{margin:0 auto;max-width:21em;font-size:var(--fs-base);line-height:2.1;
 color:var(--g2);white-space:pre-line}
@media (min-width:600px){.lead-box p{font-size:var(--fs-md)}}

/* ── sticky nav ── */
.nav{position:sticky;top:0;z-index:30;background:rgba(246,248,251,.94);
 backdrop-filter:blur(10px);border-bottom:1px solid var(--line);
 padding-top:env(safe-area-inset-top)}
.nav ol{display:flex;gap:var(--s2);overflow-x:auto;list-style:none;margin:0;
 padding:var(--s2) var(--s4);scrollbar-width:none;-webkit-overflow-scrolling:touch}
.nav ol::-webkit-scrollbar{display:none}
.nav a{flex:0 0 auto;display:flex;flex-direction:column;align-items:center;justify-content:center;
 min-width:52px;min-height:44px;padding:var(--s1) var(--s2);border:1px solid var(--line);
 border-radius:var(--r);background:var(--paper);text-decoration:none;color:var(--g2);
 font-size:var(--fs-xs);line-height:1.4;transition:transform var(--t-fast) var(--ease),border-color var(--t-fast)}
.nav a b{font-size:var(--fs-sm);color:var(--ink);font-weight:600}
.nav a:hover{border-color:var(--sky);transform:translateY(-1px)}

/* ── urgent ── */
.urgent{margin:var(--s6) 0 0;border:1px solid var(--berry);border-radius:var(--r-lg);
 background:var(--berry-soft);padding:var(--s4);box-shadow:var(--sh-1)}
.urgent>h2{font-size:var(--fs-lg);color:var(--berry);margin-bottom:var(--s2)}
.urgent>p.note{font-size:var(--fs-sm);color:var(--g2);margin-bottom:var(--s4);line-height:1.7}
.todo{background:var(--paper);border:1px solid #EBD3D6;border-radius:var(--r);
 padding:var(--s3) var(--s4);margin-bottom:var(--s3)}
.todo:last-child{margin-bottom:0}
.todo .dl{display:inline-block;font-size:var(--fs-xs);font-weight:700;color:#FFF;
 background:var(--berry);padding:2px var(--s2);border-radius:var(--r-sm);line-height:1.6}
.todo h3{font-size:var(--fs-md);margin:var(--s2) 0}
.todo p{font-size:var(--fs-sm);color:var(--g2);line-height:1.75;margin:0 0 var(--s2)}
.todo p.x{color:var(--berry)}
.btn{display:inline-flex;align-items:center;gap:6px;min-height:44px;padding:0 var(--s4);
 border:1px solid var(--sky);border-radius:var(--r);background:var(--paper);
 color:var(--sky-ink);text-decoration:none;font-size:var(--fs-sm);font-weight:600;
 transition:transform var(--t-fast) var(--ease),background var(--t-fast)}
.btn:hover{background:var(--sky-soft);transform:translateY(-1px)}

/* ── day ── */
.day{margin-top:var(--s7);scroll-margin-top:72px}
.day-head{display:flex;align-items:baseline;gap:var(--s3);flex-wrap:wrap;margin-bottom:var(--s3)}
.day-head .dt{font-size:var(--fs-xl);font-weight:700;letter-spacing:.02em}
.day-head .dw{font-size:var(--fs-sm);color:var(--g3)}
.day-head .dc{font-size:var(--fs-xs);color:var(--sky-ink);border:1px solid var(--sky);
 border-radius:var(--r-sm);padding:1px var(--s2);line-height:1.7}
.day figure{margin:0 0 var(--s4);border-radius:var(--r-lg);overflow:hidden;box-shadow:var(--sh-1)}
.day figure img{width:100%;aspect-ratio:3/2;object-fit:cover}
.day .lead{font-size:var(--fs-md);line-height:1.95;color:var(--g2);margin-bottom:var(--s4)}
.anchor{display:flex;gap:var(--s2);align-items:flex-start;background:var(--sky-soft);
 border-left:4px solid var(--sky);border-radius:0 var(--r) var(--r) 0;
 padding:var(--s3) var(--s4);margin-bottom:var(--s4);font-size:var(--fs-sm);
 color:var(--sky-ink);line-height:1.75}
.anchor b{display:block;font-size:var(--fs-xs);letter-spacing:.1em;opacity:.8;margin-bottom:2px}
.anchor .an-note{display:block;margin-top:var(--s2);color:var(--g2);font-size:var(--fs-xs)}
.menu-hint{font-size:var(--fs-sm);color:var(--g3);margin-bottom:var(--s3)}
.chap{position:relative;margin:0 0 var(--s5);padding:var(--s4) 0 0;
 border-top:2px solid var(--sky);font-size:var(--fs-sm);line-height:1.9;color:var(--g3)}

/* ── card ── */
.card{background:var(--paper);border:1px solid var(--line);border-radius:var(--r-lg);
 margin-bottom:var(--s3);overflow:hidden;box-shadow:var(--sh-1)}
.card>summary{list-style:none;cursor:pointer;display:flex;gap:var(--s3);align-items:flex-start;
 min-height:44px;padding:var(--s4);transition:background var(--t-fast)}
.card>summary::-webkit-details-marker{display:none}
.card>summary:hover{background:var(--line-soft)}
.ic{width:26px;height:26px;flex:0 0 26px;margin-top:2px;fill:none;stroke:currentColor;
 stroke-width:1.5;stroke-linecap:round;stroke-linejoin:round}
.card .sm-main{flex:1 1 auto;min-width:0}
.card .tag{display:inline-block;font-size:var(--fs-xs);font-weight:700;letter-spacing:.06em;
 line-height:1.7;margin-bottom:var(--s1)}
.card h4{font-size:var(--fs-md);font-weight:700;margin-bottom:2px}
.card .ja{font-size:var(--fs-xs);color:var(--g3);line-height:1.6;margin-bottom:var(--s2)}
.card .hook{font-size:var(--fs-sm);color:var(--g2);line-height:1.8}
.card .chev{flex:0 0 18px;align-self:center;color:var(--g3);transition:transform var(--t) var(--ease)}
.card[open] .chev{transform:rotate(180deg)}
.card .body{padding:0 var(--s4) var(--s4);border-top:1px solid var(--line-soft)}
.fld{margin-top:var(--s4)}
.fld>h5{font-size:var(--fs-xs);letter-spacing:.12em;color:var(--g3);font-weight:700;
 margin-bottom:var(--s2);line-height:1.7}
.fld p,.fld li{font-size:var(--fs-sm);color:var(--g2);line-height:1.8}
.fld p{margin:0 0 var(--s2)}
.fld p:last-child{margin-bottom:0}
.fld b{color:var(--ink)}
.fld.warn{background:#FFF8F0;border:1px solid #F0DCC2;border-radius:var(--r);padding:var(--s3)}
.fld.warn>h5{color:var(--gold)}
.fld.anch{background:var(--sky-soft);border-radius:var(--r);padding:var(--s3)}
.fld.anch>h5{color:var(--sky-ink)}
.ar{width:14px;height:14px;flex:0 0 14px}
.acts{display:flex;gap:var(--s2);flex-wrap:wrap;margin-top:var(--s4)}

/* ── solo ── */
.solo{background:var(--paper);border:1px solid var(--line);border-radius:var(--r-lg);
 padding:var(--s4);box-shadow:var(--sh-1)}
.solo section+section{margin-top:var(--s5);padding-top:var(--s4);border-top:1px solid var(--line-soft)}
.solo h4{font-size:var(--fs-md);margin-bottom:var(--s2)}
.solo p{font-size:var(--fs-sm);color:var(--g2);line-height:1.85}

/* ── footer ── */
.foot{margin-top:var(--s7);padding-top:var(--s5);border-top:1px solid var(--line);
 font-size:var(--fs-xs);color:var(--g3);line-height:1.9}
.foot b{color:var(--g2)}

/* ── reveal ── */
.rv{opacity:0;transform:translateY(14px);
 transition:opacity var(--t-slow) var(--ease-out),transform var(--t-slow) var(--ease-out)}
.rv.in{opacity:1;transform:none}

@media (min-width:600px){
 .hero h1{font-size:42px}
 .day-head .dt{font-size:32px}
}
@media (prefers-reduced-motion:reduce){
 *,*::before,*::after{animation:none!important;transition:none!important;scroll-behavior:auto!important}
 .rv{opacity:1!important;transform:none!important}
}
"""

JS = """
(function(){
 var io=new IntersectionObserver(function(es){
  es.forEach(function(e){if(e.isIntersecting){e.target.classList.add('in');io.unobserve(e.target)}})
 },{rootMargin:'0px 0px -8% 0px'});
 document.querySelectorAll('.rv').forEach(function(n){io.observe(n)});
})();
"""

def flds(c):
    o=[]
    def blk(t, items, cls=""):
        if not items: return
        body = "".join("<li>%s</li>" % x for x in items) if len(items)>1 else "<p>%s</p>" % items[0]
        tag = "ul" if len(items)>1 else ""
        inner = "<ul>%s</ul>"%body if tag else body
        o.append('<div class="fld %s"><h5>%s</h5>%s</div>' % (cls, t, inner))
    blk("怎么去", c["transit"])
    blk("建议时段", [c["time"]])
    blk("时间与花费", c["cost"])
    blk("要不要预约", [c["book"]])
    blk("适合谁", [c["who"]])
    blk("到了之后", c["deep"])
    blk("别踩这些", c["trap"], "warn")
    blk("赶不赶得上", [c["anchor"]], "anch")
    acts=[]
    if c["url"]: acts.append('<a class="btn" href="%s" target="_blank" rel="noopener">官网<svg class="ar" viewBox="0 0 16 16" fill="none" stroke="currentColor" stroke-width="1.8" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M5 11L11 5M6 5h5v5"/></svg></a>'%c["url"])
    if c["gmap"]: acts.append('<a class="btn" href="%s" target="_blank" rel="noopener">地图<svg class="ar" viewBox="0 0 16 16" fill="none" stroke="currentColor" stroke-width="1.8" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M5 11L11 5M6 5h5v5"/></svg></a>'%gmap(c["gmap"]))
    if acts: o.append('<div class="acts">%s</div>'%"".join(acts))
    return "".join(o)

CHEV = '<svg class="chev" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" aria-hidden="true"><path d="M6 9l6 6 6-6"/></svg>'

def card(c):
    name, col = CATS[c["cat"]]
    return ('<details class="card rv"><summary>'
      '<span style="color:%s">%s</span>'
      '<span class="sm-main"><span class="tag" style="color:%s">%s</span>'
      '<h4>%s</h4><p class="ja">%s</p><p class="hook">%s</p></span>%s</summary>'
      '<div class="body">%s</div></details>') % (
      col, icon(c["cat"]), col, name, esc(c["zh"]), esc(c["ja"]), c["hook"], CHEV, flds(c))

def overview():
    st="".join(
      '<div class="st"><span class="hd"><span class="n">%s</span><span class="dd">%s</span><b>%s</b></span>'
      '<span class="ho">%s</span><span class="no">%s</span></div>'
      % (x["n"], x["d"], esc(x["place"]), x["hotel"], x["note"]) for x in STAYS)
    mv="".join('<li><span class="md">%s</span><b>%s</b><span>%s</span></li>'
               % (x["d"], esc(x["t"]), x["how"]) for x in MOVES)
    cards=[]
    for d in DAYS:
        did=d["d"].replace("/","")
        if d["kind"]=="menu":
            names=[CATS[c["cat"]][0] for c in d["cards"]]
            dots='<span class="cats" role="img" aria-label="当天备选：%s">%s</span>' % (
                 "、".join(names),
                 "".join('<i style="background:%s"></i>'%CATS[c["cat"]][1] for c in d["cards"]))
        else:
            dots=""
        cards.append(
          '<a class="ov-card" href="#d%s"><span class="im">'
          '<img src="img2/web/%s.webp" width="1100" height="733" loading="lazy" decoding="async" alt=""></span>'
          '<span class="bd"><span class="dd">%s %s · %s</span><span class="th">%s</span>'
          '<span class="tt">%s</span>%s</span></a>'
          % (did, d["img"], d["d"], d["w"], esc(d["city"]), esc(d["th"]), esc(d["tt"]), dots))
    return ('<section class="ov rv" id="ov" aria-labelledby="ov-h"><h2 id="ov-h">十天，怎么走</h2>'
            '<p class="ov-sub">%s</p><div class="ov-stay">%s</div><ul class="ov-move">%s</ul>'
            '<div class="ov-grid">%s</div></section>') % (esc(OV_SUB), st, mv, "".join(cards))

def build():
    nav='<li><a href="#ov"><b>概览</b>全程</a></li>'+"".join('<li><a href="#d%s"><b>%s</b>%s</a></li>'%(d["d"].replace("/",""),d["d"],d["w"][1:]) for d in DAYS)
    urg="".join(
      '<div class="todo"><span class="dl">%s</span><h3>%s</h3><p>%s</p>%s<a class="btn" href="%s" target="_blank" rel="noopener">%s<svg class="ar" viewBox="0 0 16 16" fill="none" stroke="currentColor" stroke-width="1.8" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M5 11L11 5M6 5h5v5"/></svg></a></div>'
      % (u["deadline"],esc(u["title"]),u["body"],('<p class="x">%s</p>'%u["extra"]) if u["extra"] else "",u["url"],u["cta"])
      for u in URGENT)

    secs=[]
    for d in DAYS:
        did=d["d"].replace("/","")
        head=('<div class="day-head"><span class="dt">%s</span><span class="dw">%s</span>'
              '<span class="dc">%s</span></div>')%(d["d"],d["w"],d["city"])
        fig=('<figure class="rv"><img src="img2/web/%s.webp" width="1100" height="733" loading="lazy" '
             'decoding="async" alt="%s %s 示意插画"></figure>')%(d["img"],d["d"],d["city"])
        anc=""
        if d.get("anchor"):
            note='<span class="an-note">%s</span>'%d["anchor_note"] if d.get("anchor_note") else ""
            m=('<br><a href="%s" target="_blank" rel="noopener">在地图上打开<svg class="ar" viewBox="0 0 16 16" fill="none" stroke="currentColor" stroke-width="1.8" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M5 11L11 5M6 5h5v5"/></svg></a>'%gmap(d["anchor_map"])) if d.get("anchor_map") else ""
            anc='<div class="anchor rv"><div><b>今天的硬时间</b>%s%s%s</div></div>'%(d["anchor"],m,note)
        if d["kind"]=="menu":
            body=('<p class="menu-hint rv">五选一，或者挑两条拼一天。点开看细节。</p>'
                  +"".join(card(c) for c in d["cards"]))
        else:
            body='<div class="solo rv">%s</div>'%"".join(
              "<section><h4>%s</h4>%s</section>"%(esc(b["h"]),"".join("<p>%s</p>"%x for x in b["body"]))
              for b in d["blocks"])
        chap=""
        if d["d"]=="12/20": chap='<p class="chap rv">%s</p>'%CH_TOKYO
        if d["d"]=="12/24": chap='<p class="chap rv">%s</p>'%CH_HOKKAIDO
        secs.append('<section class="day" id="d%s">%s%s%s<p class="lead rv">%s</p>%s%s</section>'
                    %(did,head,fig,chap,d["lead"],anc,body))

    foot=("""<footer class="foot">
<p><b>所有营业时间、票价、耗时、班次均带官方链接，查询日 2026-12-19。</b>
日本的营业时间与活动随天气和季节变动，出发前请点开各条的官网链接复核一遍。</p>
<p>标注「第三方来源」「未核实」「以官网为准」的，是我没能从主办方官网拿到原文的部分，
不要当成确定数字用。凡是没有来源的时间、金额、距离，这份路书里一律没写。</p>
<p>电车耗时与车费来自 Yahoo!乗換案内（transit.yahoo.co.jp），按当日时刻检索，IC 卡费。
出发前用同一工具复核一遍班次。</p>
</footer>""")

    doc = ('<!DOCTYPE html>\n<html lang="zh-CN"><head><meta charset="utf-8">'
     '<meta name="viewport" content="width=device-width,initial-scale=1,viewport-fit=cover">'
     '<meta name="color-scheme" content="light">'
     '<title>%s · %s</title><style>%s</style></head><body>'
     '<header class="hero"><figure><img src="img2/web/cover.webp" width="1100" height="733" '
     'alt="冬日东京湾的单轨列车与海湾，封面插画"><div class="veil"></div>'
     '<div class="ttl"><h1>%s</h1><p class="sub">%s</p></div></figure></header>'
     '<div class="lead-box"><p>%s</p></div>'
     '<nav class="nav" aria-label="日期导航"><ol>%s</ol></nav>'
     '<main class="wrap">%s<section class="urgent rv"><h2>出发前要做掉的四件事</h2>'
     '<p class="note">这几件都有硬截止，错过就没了。按截止时间排的。</p>%s</section>'
     '%s%s</main><script>%s</script></body></html>') % (
      TITLE, SUB, CSS, TITLE, SUB, esc(COVER_LEAD), nav, overview(), urg, "".join(secs), foot, JS)
    io.open("index.html","w",encoding="utf-8",newline="\n").write(doc)
    print("index.html", len(doc.encode("utf-8")), "bytes")

if __name__=="__main__": build()
