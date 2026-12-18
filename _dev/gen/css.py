# -*- coding: utf-8 -*-
"""CSS template for the Oh My Pi addons site (dark theme, RTL Arabic, no external deps)."""

CSS = r'''
/* ===== Oh My Pi Addons — Dark Theme (RTL) ===== */
:root{
  --bg:#0d1117; --bg2:#10161f; --card:#161b22; --card2:#1b222c;
  --bd:#30363d; --bd2:#3d444d;
  --tx:#e6edf3; --tx2:#9aa7b4; --tx3:#6e7b8b;
  --acc:#a371f7; --acc2:#39d2c0; --accsoft:rgba(163,113,247,.14);
  --warn:#e3b341; --ok:#3fb950; --shadow:0 8px 30px rgba(0,0,0,.35);
  --r:14px; --r2:9px;
  --mono:ui-monospace,"SFMono-Regular","Cascadia Mono","Consolas","Liberation Mono",monospace;
}
*{box-sizing:border-box;margin:0;padding:0}
html{scroll-behavior:smooth}
body{
  background:
    radial-gradient(900px 480px at 85% -10%,rgba(163,113,247,.16),transparent 60%),
    radial-gradient(800px 420px at 0% 0%,rgba(57,210,192,.10),transparent 55%),
    var(--bg);
  color:var(--tx);
  font-family:"Segoe UI","Noto Sans Arabic",Tahoma,Arial,sans-serif;
  font-size:15px;line-height:1.75;
  direction:rtl;
  min-height:100vh;
}
a{color:var(--acc2);text-decoration:none}
a:hover{text-decoration:underline}
.wrap{max-width:1240px;margin:0 auto;padding:0 20px}

/* ===== Header ===== */
header.site{
  position:sticky;top:0;z-index:50;
  background:rgba(13,17,23,.82);backdrop-filter:blur(10px);
  border-bottom:1px solid var(--bd);
}
.hrow{display:flex;align-items:center;gap:16px;padding:12px 0;flex-wrap:wrap}
.logo{display:flex;align-items:center;gap:10px;font-weight:800;font-size:19px;color:var(--tx)}
.logo .mark{
  width:38px;height:38px;border-radius:11px;flex:0 0 38px;
  display:grid;place-items:center;
  background:linear-gradient(135deg,var(--acc),#7c5bd9 60%,var(--acc2));
  color:#fff;font-family:var(--mono);font-size:17px;font-weight:700;
  box-shadow:0 0 0 1px rgba(255,255,255,.08) inset,var(--shadow);
}
.logo small{display:block;font-size:11px;font-weight:500;color:var(--tx2);letter-spacing:.4px}
.spacer{flex:1}
.searchbox{position:relative;flex:1 1 300px;max-width:560px}
.searchbox svg{position:absolute;inset-inline-start:12px;top:50%;transform:translateY(-50%);width:16px;height:16px;color:var(--tx3);pointer-events:none}
#q{
  width:100%;padding:10px 38px 10px 14px;border-radius:var(--r2);
  border:1px solid var(--bd);background:var(--bg2);color:var(--tx);
  font:inherit;font-size:14px;outline:none;transition:border .15s;
}
#q:focus{border-color:var(--acc);box-shadow:0 0 0 3px var(--accsoft)}
.counters{display:flex;gap:8px;flex-wrap:wrap}
.chipstat{
  display:inline-flex;align-items:center;gap:6px;
  font-size:12px;color:var(--tx2);
  background:var(--card);border:1px solid var(--bd);border-radius:999px;
  padding:4px 11px;
}
.chipstat b{color:var(--tx);font-family:var(--mono);font-size:12.5px}
.chipstat .dot{width:7px;height:7px;border-radius:50%;background:var(--acc2)}

/* ===== Hero (brief overview) ===== */
.hero{
  border:1px solid var(--bd);border-radius:var(--r);
  background:linear-gradient(180deg,rgba(163,113,247,.07),rgba(22,27,34,.6)),var(--card);
  padding:26px 26px 22px;margin:26px 0 18px;box-shadow:var(--shadow);
}
.hero h1{font-size:25px;line-height:1.5;margin-bottom:6px}
.hero h1 em{font-style:normal;color:var(--acc2)}
.hero .sub{color:var(--tx2);font-size:14px;max-width:920px}
.hero .sub .lat{direction:ltr;unicode-bidi:isolate;font-family:var(--mono);font-size:12px;color:var(--acc2);background:rgba(57,210,192,.08);border:1px solid rgba(57,210,192,.25);border-radius:5px;padding:0 6px;white-space:nowrap}
.hero .stats{display:flex;gap:26px;flex-wrap:wrap;margin:18px 0 4px;padding:14px 0;border-top:1px dashed var(--bd);border-bottom:1px dashed var(--bd)}
.hero .stat{min-width:110px}
.hero .stat b{display:block;font-family:var(--mono);font-size:21px;color:var(--acc);line-height:1.3}
.hero .stat span{font-size:12px;color:var(--tx2)}
.hero .install{margin-top:14px;display:flex;flex-direction:column;gap:9px}
.hero .install .lbl{font-size:13px;color:var(--tx2)}
.install-row{display:flex;gap:10px;flex-wrap:wrap}
.cmd{
  display:inline-flex;align-items:center;gap:10px;direction:ltr;unicode-bidi:isolate;
  font-family:var(--mono);font-size:12.5px;color:#c9d1d9;
  background:var(--bg2);border:1px solid var(--bd);border-radius:var(--r2);
  padding:8px 12px;position:relative;
}
.cmd b{color:var(--acc2);font-weight:600}
.cmd .cur{color:var(--warn)}

/* ===== Filter bar ===== */
.filterbar{
  position:sticky;top:61px;z-index:40;
  background:rgba(13,17,23,.88);backdrop-filter:blur(8px);
  border-bottom:1px solid var(--bd);padding:10px 0 12px;
}
.cats{display:flex;gap:8px;flex-wrap:wrap;margin-bottom:10px}
.fchip{
  display:inline-flex;align-items:center;gap:7px;cursor:pointer;user-select:none;
  font-size:12.5px;color:var(--tx2);
  background:var(--card);border:1px solid var(--bd);border-radius:999px;
  padding:5px 12px;transition:all .15s;
}
.fchip:hover{border-color:var(--acc);color:var(--tx)}
.fchip.on{background:var(--accsoft);border-color:var(--acc);color:var(--tx)}
.fchip .n{font-family:var(--mono);font-size:11px;color:var(--tx3);background:rgba(255,255,255,.05);border-radius:999px;padding:0 7px;line-height:18px}
.fchip.on .n{color:var(--acc2)}
.fchip.star{gap:6px}
.fchip.star.on{background:rgba(227,179,65,.13);border-color:var(--warn);color:#ffd98a}
.controls{display:flex;gap:10px;flex-wrap:wrap;align-items:center}
.sel{
  font:inherit;font-size:13px;color:var(--tx);
  background:var(--card);border:1px solid var(--bd);border-radius:var(--r2);
  padding:7px 12px;outline:none;cursor:pointer;
}
.sel:focus{border-color:var(--acc)}
.tagchip{
  display:none;align-items:center;gap:8px;font-size:12.5px;
  background:var(--accsoft);border:1px solid var(--acc);color:var(--tx);
  border-radius:999px;padding:5px 12px;
}
.tagchip.show{display:inline-flex}
.tagchip button{background:none;border:0;color:var(--tx2);cursor:pointer;font-size:14px;line-height:1}
.reset{font-size:12.5px;color:var(--tx3);background:none;border:0;cursor:pointer;text-decoration:underline dotted}
.reset:hover{color:var(--acc2)}
.resultline{display:flex;justify-content:space-between;align-items:center;gap:10px;flex-wrap:wrap;margin:14px 2px 12px;color:var(--tx2);font-size:13px}
.resultline b{color:var(--acc2);font-family:var(--mono)}

/* ===== Cards grid ===== */
.grid{display:grid;grid-template-columns:repeat(auto-fill,minmax(340px,1fr));gap:16px;padding-bottom:40px}
.card{
  display:flex;flex-direction:column;gap:10px;
  background:var(--card);border:1px solid var(--bd);border-radius:var(--r);
  padding:16px 16px 13px;position:relative;overflow:hidden;
  transition:border-color .15s,transform .15s;
}
.card::before{
  content:"";position:absolute;inset-inline-start:0;top:0;bottom:0;width:3px;
  background:linear-gradient(180deg,var(--acc),var(--acc2));opacity:.75;
}
.card:hover{border-color:var(--bd2);transform:translateY(-2px)}
.card-top{display:flex;align-items:flex-start;justify-content:space-between;gap:10px}
.pname{
  direction:ltr;unicode-bidi:isolate;font-family:var(--mono);font-weight:700;
  font-size:15.5px;color:var(--tx);overflow-wrap:anywhere;line-height:1.4;
}
.pname:hover{color:var(--acc2);text-decoration:none}
.fav{
  flex:0 0 30px;width:30px;height:30px;border-radius:8px;cursor:pointer;
  display:grid;place-items:center;color:var(--tx3);
  background:var(--bg2);border:1px solid var(--bd);transition:all .15s;
}
.fav svg{width:15px;height:15px}
.fav:hover{color:var(--warn);border-color:var(--warn)}
.fav.on{color:#ffd98a;border-color:var(--warn);background:rgba(227,179,65,.12)}
.badges{display:flex;gap:7px;flex-wrap:wrap}
.badge{
  font-size:11px;border-radius:6px;padding:2.5px 9px;
  border:1px solid transparent;line-height:1.7;
}
.badge.t-ext{background:rgba(163,113,247,.13);color:#c9a5ff;border-color:rgba(163,113,247,.35)}
.badge.t-skl{background:rgba(57,210,192,.12);color:#5ee0cd;border-color:rgba(57,210,192,.3)}
.badge.t-thm{background:rgba(227,179,65,.12);color:#ecc670;border-color:rgba(227,179,65,.3)}
.badge.t-prm{background:rgba(56,139,253,.12);color:#7ab5ff;border-color:rgba(56,139,253,.3)}
.badge.t-pkg{background:rgba(139,148,158,.13);color:#a8b3bf;border-color:rgba(139,148,158,.6)}
.badge.cat{background:transparent;border-color:var(--bd);color:var(--tx2)}
.badge.dl{margin-inline-start:auto;font-family:var(--mono);background:transparent;border-color:rgba(57,210,192,.3);color:var(--acc2)}
.card .desc{
  color:var(--tx2);font-size:13px;line-height:1.8;flex:1;
  display:-webkit-box;-webkit-line-clamp:3;-webkit-box-orient:vertical;overflow:hidden;
}
.tags{display:flex;gap:6px;flex-wrap:wrap}
.tag{
  direction:ltr;font-family:var(--mono);font-size:11px;color:var(--tx2);
  background:var(--bg2);border:1px solid var(--bd);border-radius:6px;
  padding:1.5px 8px;cursor:pointer;transition:all .15s;
}
.tag:hover{color:var(--acc2);border-color:var(--acc2)}
.card-acts{display:flex;align-items:center;justify-content:space-between;gap:10px;border-top:1px dashed var(--bd);padding-top:10px;margin-top:2px}
.copy{
  display:inline-flex;align-items:center;gap:7px;cursor:pointer;
  font:inherit;font-size:12.5px;color:var(--tx2);
  background:var(--bg2);border:1px solid var(--bd);border-radius:8px;
  padding:6px 12px;transition:all .15s;
}
.copy svg{width:13px;height:13px}
.copy:hover{color:var(--acc2);border-color:var(--acc2)}
.copy.done{color:var(--ok);border-color:var(--ok)}
.more{font-size:13px;display:inline-flex;align-items:center;gap:5px}
.more svg{width:13px;height:13px}
.empty{
  border:1px dashed var(--bd2);border-radius:var(--r);color:var(--tx2);
  padding:40px 20px;text-align:center;font-size:14px;background:rgba(22,27,34,.5);
}

/* ===== Footer ===== */
footer.site{border-top:1px solid var(--bd);margin-top:30px;padding:24px 0 34px;color:var(--tx2);font-size:12.5px}
footer.site .cols{display:flex;gap:40px;flex-wrap:wrap;justify-content:space-between}
footer.site h4{font-size:13px;color:var(--tx);margin-bottom:8px}
footer.site a{color:var(--acc2)}
footer.site ul{list-style:none;display:flex;flex-direction:column;gap:5px}

/* ===== Detail pages ===== */
.crumbs{display:flex;align-items:center;gap:8px;color:var(--tx3);font-size:13px;padding:18px 0 6px;flex-wrap:wrap}
.crumbs a{color:var(--tx2)}
.crumbs a:hover{color:var(--acc2)}
.crumbs .sep{opacity:.5}
.dhero{
  border:1px solid var(--bd);border-radius:var(--r);background:var(--card);
  padding:24px 26px;margin:10px 0 18px;box-shadow:var(--shadow);position:relative;overflow:hidden;
}
.dhero::after{
  content:"";position:absolute;inset-inline-end:0;top:0;bottom:0;width:3px;
  background:linear-gradient(180deg,var(--acc),var(--acc2));
}
.dhero h1{direction:ltr;unicode-bidi:isolate;text-align:right;font-family:var(--mono);font-size:26px;overflow-wrap:anywhere;line-height:1.35}
.dhero .meta{display:flex;gap:8px;flex-wrap:wrap;margin:12px 0 4px;color:var(--tx2);font-size:12.5px}
.dhero .badges{margin-top:10px}
.installbox{
  margin-top:18px;border:1px solid var(--bd);border-radius:var(--r2);
  background:var(--bg2);padding:12px 14px;
}
.installbox .lbl{font-size:12px;color:var(--tx3);margin-bottom:8px}
.installbox .row{display:flex;gap:10px;align-items:center;flex-wrap:wrap}
.installbox code{
  direction:ltr;unicode-bidi:isolate;display:inline-block;font-family:var(--mono);
  font-size:13px;color:#c9d1d9;background:var(--card2);
  border:1px solid var(--bd2);border-radius:7px;padding:7px 12px;overflow-wrap:anywhere;
}
.installbox code b{color:var(--acc2);font-weight:600}
section.doc{margin:20px 0}
section.doc > h2{
  font-size:18px;color:var(--tx);margin-bottom:12px;
  display:flex;align-items:center;gap:10px;
}
section.doc > h2::before{content:"";width:4px;height:22px;border-radius:3px;background:linear-gradient(180deg,var(--acc),var(--acc2))}
section.doc p{color:var(--tx2);font-size:14px;margin-bottom:10px}
section.doc ul,section.doc ol{margin:0 18px 10px 0;color:var(--tx2);font-size:14px}
section.doc li{margin-bottom:7px}
section.doc li::marker{color:var(--acc)}
section.doc code{direction:ltr;unicode-bidi:isolate;font-family:var(--mono);font-size:12.5px;background:var(--card2);border:1px solid var(--bd);border-radius:5px;padding:1px 7px;color:var(--acc2)}
.infotable{width:100%;border-collapse:collapse;font-size:13.5px}
.infotable th,.infotable td{border:1px solid var(--bd);padding:9px 13px;text-align:right}
.infotable th{color:var(--tx2);background:var(--bg2);width:180px;font-weight:600}
.infotable td{color:var(--tx)}
.infotable td .ltr{direction:ltr;unicode-bidi:isolate;font-family:var(--mono);font-size:12.5px;overflow-wrap:anywhere}
.infotable a{direction:ltr;unicode-bidi:isolate;font-family:var(--mono);font-size:12.5px}
.related{display:grid;grid-template-columns:repeat(auto-fill,minmax(280px,1fr));gap:12px}
.relcard{
  display:flex;flex-direction:column;gap:8px;border:1px solid var(--bd);border-radius:var(--r2);
  background:var(--card);padding:13px 15px;transition:border-color .15s;
}
.relcard:hover{border-color:var(--acc)}
.relcard .pname{font-size:13.5px}
.relcard .rdl{font-family:var(--mono);font-size:11.5px;color:var(--acc2)}
.relcard .rdesc{font-size:12.5px;color:var(--tx2);line-height:1.7;display:-webkit-box;-webkit-line-clamp:2;-webkit-box-orient:vertical;overflow:hidden}
.note{
  border:1px solid rgba(227,179,65,.4);background:rgba(227,179,65,.08);
  color:var(--tx);font-size:13px;border-radius:var(--r2);padding:12px 16px;margin-top:16px;
}
.note b{color:#ecc670}
.backtop{
  position:fixed;inset-inline-start:20px;bottom:20px;z-index:60;
  width:42px;height:42px;border-radius:12px;border:1px solid var(--bd);
  background:var(--card);color:var(--tx2);cursor:pointer;display:grid;place-items:center;
  box-shadow:var(--shadow);
}
.backtop:hover{color:var(--acc2);border-color:var(--acc2)}

@media (max-width:720px){
  .hrow{gap:10px}
  .hero{padding:18px}
  .hero h1{font-size:20px}
  .dhero h1{font-size:20px}
  .filterbar{position:static;top:0}
  header.site{position:static}
  .infotable th{width:120px}
}
'''
