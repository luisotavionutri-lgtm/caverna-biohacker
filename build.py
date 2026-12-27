"""Gera o site estático da Caverna Biohacker: content/posts/*.md -> dist/.
Uso: python3 build.py   (SITE_URL e ADSENSE_CLIENT opcionais por variável de ambiente)"""
import html, json, math, os, re, shutil, subprocess, sys, unicodedata
from datetime import date, datetime, timezone
from email.utils import format_datetime
from pathlib import Path
import figuras
import markdown
from PIL import Image, ImageDraw, ImageFont

ROOT = Path(__file__).parent
OUT = ROOT / "dist"
SITE = os.environ.get("SITE_URL", "https://aprimoramentohumano.netlify.app").rstrip("/")
INDEXNOW_KEY = "70ae5664119fc90f5a4bcf7cb5c205c0"  # chave pública do IndexNow (Bing/Yandex); o arquivo <chave>.txt vai na raiz
ADSENSE = os.environ.get("ADSENSE_CLIENT", "ca-pub-4775506909572152").strip()
GA_ID = os.environ.get("GA_ID", "G-NFDE92YNEW").strip()  # Google Analytics 4; vazio = sem analytics
NAME = "Caverna Biohacker"
TAGLINE = "A biblioteca brasileira de peptídeos, fármacos, nootrópicos, hormônios e aprimoramento humano"
AUTHOR = {"name": "Luis Otávio", "url": f"{SITE}/sobre/",
          "sameAs": ["https://www.instagram.com/luisotavioprime/", "https://www.youtube.com/@luisotavioprime",
                     "http://lattes.cnpq.br/5638906504138138", "https://orcid.org/0000-0002-9835-8566", "https://scholar.google.com.br/citations?user=7_TBw4sAAAAJ"]}
CTA_URL = "https://lcteamconsultoria.netlify.app"
NEWSLETTER = os.environ.get("NEWSLETTER_URL", "https://biohackingbrasil.substack.com").rstrip("/")  # ex.: https://cavernabiohacker.substack.com; vazio = bloco escondido

CATS = {
    "peptideos": ("Peptídeos", "Peptídeos terapêuticos e experimentais: mecanismo, evidência científica, riscos e status na Anvisa."),
    "farmacos": ("Fármacos", "Medicamentos usados em emagrecimento, metabolismo e longevidade, explicados com base em estudos."),
    "nootropicos": ("Nootrópicos", "Substâncias para foco, memória e desempenho cognitivo: o que funciona e o que é marketing."),
    "hormonios": ("Hormônios", "Testosterona, GH, tireoide e outros hormônios: fisiologia, reposição e exames."),
    "aprimoramento": ("Aprimoramento humano", "Biohacking, sono, longevidade e performance física e mental baseados em evidência."),
}

e = html.escape


def parse(path, hub=False, tool=False):
    raw = path.read_text(encoding="utf-8")
    m = re.match(r"^---\n(.*?)\n---\n(.*)$", raw, re.S)
    if not m:
        sys.exit(f"{path.name}: falta o cabeçalho ---")
    meta = {"faq": [], "source": []}
    for line in m.group(1).splitlines():
        if ":" not in line:
            continue
        k, v = line.split(":", 1)
        k, v = k.strip(), v.strip()
        if k in ("faq", "source"):
            meta[k].append([p.strip() for p in v.split(" | ", 1)])
        else:
            meta[k] = v
    for req in ("title", "slug", "description", "date") + (() if hub or tool else ("category",)):
        if not meta.get(req):
            sys.exit(f"{path.name}: campo obrigatório '{req}' vazio")
    if not (hub or tool) and meta["category"] not in CATS:
        sys.exit(f"{path.name}: categoria '{meta['category']}' não existe ({', '.join(CATS)})")
    if len(meta["title"]) > 60:
        print(f"aviso: {path.name}: title com {len(meta['title'])} caracteres (o Google corta perto de 60)")
    if len(meta["description"]) > 165:
        print(f"aviso: {path.name}: description com {len(meta['description'])} caracteres (ideal ≤ 160)")
    if meta.get("video"):  # video: <id do YouTube> | <título> | <AAAA-MM-DD>
        vid, vt, vd = (meta["video"].split(" | ") + ["", ""])[:3]
        meta["video"] = {"id": vid.strip(), "title": vt.strip() or meta["title"], "date": vd.strip() or meta["date"]}
    meta["tags"] = [t.strip() for t in meta.get("tags", "").split(",") if t.strip()]
    meta["updated"] = meta.get("updated") or meta["date"]
    md = markdown.Markdown(extensions=["toc", "tables", "attr_list"], extension_configs={"toc": {"toc_depth": "2-3"}})
    meta["html"] = md.convert(figuras.render(m.group(2), path.name))
    meta["toc"] = md.toc
    words = len(re.findall(r"\w+", m.group(2)))
    meta["minutes"] = max(1, math.ceil(words / 220))
    meta["url"] = f"/guia/{meta['slug']}/" if hub else f"/ferramentas/{meta['slug']}/" if tool else f"/biblioteca/{meta['slug']}/"
    return meta


def slugify(txt):
    t = unicodedata.normalize("NFD", txt.lower())
    t = "".join(c for c in t if unicodedata.category(c) != "Mn")
    return re.sub(r"-+", "-", re.sub(r"[^a-z0-9]+", "-", t)).strip("-")


def historico(path):
    """Histórico de mudanças do verbete, direto do git (vazio se o git não estiver disponível)."""
    try:
        out = subprocess.run(["git", "log", "--date=short", "--format=%ad\t%s", "--", str(path)],
                             cwd=ROOT, capture_output=True, text=True, timeout=20).stdout.strip()
    except Exception:
        return ""
    linhas = [l.split("\t", 1) for l in out.splitlines() if "\t" in l][:8]
    if not linhas:
        return ""
    itens = "".join(f'<li><time datetime="{d}">{fmt_date(d)}</time> — {e(m)}</li>' for d, m in linhas)
    return ('<details class="box sm"><summary>Histórico de atualizações deste verbete</summary>'
            f'<ul style="margin:.6em 0 0;padding-left:1.1em">{itens}</ul></details>')


def fmt_date(iso):
    y, mo, d = iso.split("-")
    meses = "jan fev mar abr mai jun jul ago set out nov dez".split()
    return f"{int(d)} {meses[int(mo) - 1]} {y}"


CSS = """
@font-face{font-family:"Bebas Neue";src:url(/fonts/bebas-neue.woff2) format("woff2");font-display:swap}
@font-face{font-family:Barlow;src:url(/fonts/barlow-400.woff2) format("woff2");font-weight:400;font-display:swap}
@font-face{font-family:Barlow;src:url(/fonts/barlow-700.woff2) format("woff2");font-weight:600 900;font-display:swap}
:root{--bg:#000;--card:#0e0b06;--line:#3a2c10;--tx:#ececec;--mut:#a89f8c;--ac:#ffc21a}
*{box-sizing:border-box}html{-webkit-text-size-adjust:100%}
body{margin:0;background:#000 radial-gradient(ellipse 90% 700px at 50% 0,#2b1d06 0,#000 100%) no-repeat;color:var(--tx);font:17px/1.7 Barlow,system-ui,-apple-system,"Segoe UI",Roboto,sans-serif}
a{color:var(--ac);text-decoration:none}a:hover{text-decoration:underline}
.w{max-width:1100px;margin:0 auto;padding:0 20px}.r{max-width:740px}
header{border-bottom:1px solid var(--line);position:sticky;top:0;background:#000;z-index:9}
header .w{display:flex;align-items:center;gap:6px;height:64px}
.logo{display:flex;align-items:center;gap:9px;flex:none;font-weight:700;letter-spacing:.04em;color:#fff;text-transform:uppercase;font-size:15px;margin-right:18px}.logo b{color:var(--ac)}.logo:hover{text-decoration:none}
.nv{display:flex;align-items:center;gap:2px;flex:1}.nv>a,.dd>summary{color:#cfcfcf;font-size:15px;padding:9px 12px;border-radius:9px;cursor:pointer;list-style:none;white-space:nowrap}
.nv>a:hover,.dd>summary:hover,.dd[open]>summary{color:#fff;background:#ffffff10;text-decoration:none}.dd>summary::-webkit-details-marker{display:none}
.dd{position:relative}.dd>summary::after{content:" ▾";font-size:11px;color:var(--mut)}
.dd>div{position:absolute;top:calc(100% + 8px);left:0;min-width:230px;background:#0b0904;border:1px solid var(--line);border-radius:12px;padding:6px;box-shadow:0 18px 40px #000a}
.dd>div a{display:block;color:#ddd;padding:10px 12px;border-radius:8px;font-size:15px}.dd>div a:hover{background:#ffffff10;color:var(--ac);text-decoration:none}
.hr{display:flex;align-items:center;gap:8px;margin-left:auto}
.ib{display:grid;place-items:center;width:42px;height:42px;border-radius:10px;color:#ddd;border:1px solid var(--line)}.ib:hover{color:var(--ac);border-color:var(--ac)}
.btn.sm{padding:9px 16px;margin:0;font-size:14px;box-shadow:none}
.mn{display:none}.mn>summary{list-style:none;cursor:pointer}.mn>summary::-webkit-details-marker{display:none}
.mn>div{position:absolute;left:0;right:0;top:64px;background:#000;border-bottom:1px solid var(--line);padding:10px 16px 18px;max-height:calc(100vh - 64px);overflow:auto}
.mn>div a{display:block;color:#ddd;padding:12px 4px;border-bottom:1px solid #ffffff0d;font-size:16px}.mn>div small{display:block;color:var(--ac);font-size:12px;letter-spacing:.08em;text-transform:uppercase;margin:14px 4px 2px}
@media(max-width:900px){.nv,.hr .btn{display:none}.mn{display:block}}
h1,h2{font-family:"Bebas Neue",Impact,sans-serif;font-weight:400;color:var(--ac);text-transform:uppercase;letter-spacing:.01em}
h1{font-size:clamp(38px,6vw,60px);line-height:1.02;margin:.3em 0 .4em}
h2{font-size:34px;line-height:1.25;margin:1.8em 0 .5em;scroll-margin-top:80px}h3{font-size:20px;margin:1.5em 0 .4em;scroll-margin-top:80px}
.mut{color:var(--mut)}.sm{font-size:14px}
.hero{padding:70px 0 40px;border-bottom:1px solid var(--line)}.hero p{font-size:20px;color:var(--mut);max-width:700px}
.grid{display:grid;gap:16px;grid-template-columns:repeat(auto-fill,minmax(250px,1fr));margin:24px 0}
.card{display:block;background:var(--card);border:1px solid var(--line);border-radius:14px;transition:border-color .2s,box-shadow .2s;padding:20px;color:var(--tx)}
.card:hover{border-color:var(--ac);box-shadow:0 0 22px #ffc21a22;text-decoration:none}.card h3{margin:.2em 0 .3em;font-size:19px}.card p{margin:0;color:var(--mut);font-size:15px;line-height:1.5}
.tag{display:inline-block;font-size:12px;text-transform:uppercase;letter-spacing:.08em;color:var(--ac);font-weight:700}
.crumbs{font-size:14px;color:var(--mut);margin-top:28px}.crumbs a{color:var(--mut)}
.toc{background:var(--card);border:1px solid var(--line);border-radius:12px;padding:14px 20px;margin:24px 0;font-size:15px}
.toc .toc{border:0;padding:0;margin:0;background:none}.toc a{display:inline-block;padding:5px 0}
.toc ul{margin:.3em 0;padding-left:18px}.toc>div>ul{padding-left:0;list-style:none}
article table{width:100%;border-collapse:collapse;font-size:15px;margin:1em 0;display:block;overflow-x:auto}
article th,article td{border:1px solid var(--line);padding:8px 10px;text-align:left}article th{background:var(--card)}
blockquote{margin:1.2em 0;padding:4px 18px;border-left:3px solid var(--ac);color:#cfcfcf;background:var(--card)}
.box{border:1px solid var(--line);border-radius:14px;padding:22px;margin:32px 0;background:var(--card)}
.cta{border-color:var(--ac);box-shadow:0 0 40px #ffc21a18}.btn{display:inline-block;background:linear-gradient(180deg,#ffd84d,#f5b301);color:#1a1200;font-weight:700;padding:13px 24px;border-radius:12px;margin-top:6px;border:1px solid #ffe28a;box-shadow:0 0 24px #f5b30155}
.btn:hover{text-decoration:none;filter:brightness(1.1)}
.box>.tag{display:block}.warn a,.calc label a{text-decoration:underline}main>.w>.tag:first-child,main>.w>h1:first-child{margin-top:32px}
.warn{border-left:3px solid #ff5a3a}.faq dt{font-weight:700;margin-top:14px}.faq dd{margin:4px 0 0}
.src li{font-size:14px;color:var(--mut);margin-bottom:6px;word-break:break-word}
.ad{margin:28px 0;min-height:280px}
.ad:has(ins[data-ad-status="unfilled"]){display:none}
.yt{position:relative;display:block;width:100%;aspect-ratio:16/9;border:1px solid var(--line);border-radius:14px;overflow:hidden;background:#000;padding:0;cursor:pointer}
.yt img{width:100%;height:100%;object-fit:cover;opacity:.85}.yt span{position:absolute;inset:0;margin:auto;width:76px;height:54px;border-radius:14px;background:var(--ac);color:#1a1200;font-size:26px;display:grid;place-items:center}
iframe.yt{border:0;cursor:auto}
.sld{position:relative}.sldt{display:flex;gap:12px;overflow-x:auto;scroll-snap-type:x mandatory;scroll-behavior:smooth;-webkit-overflow-scrolling:touch;padding-bottom:6px}.sldt::-webkit-scrollbar{height:6px}.sldt::-webkit-scrollbar-thumb{background:#ffffff26;border-radius:3px}
.sldt img{flex:0 0 min(78%,320px);scroll-snap-align:center;width:100%;height:auto;border-radius:14px;border:1px solid var(--line)}
.sldb{position:absolute;top:50%;transform:translateY(-50%);width:40px;height:40px;border-radius:50%;border:1px solid var(--line);background:#0b0904e6;color:#fff;font-size:20px;cursor:pointer;display:grid;place-items:center}
.sldb.p{left:4px}.sldb.n{right:4px}@media(hover:none){.sldb{display:none}}
.who{display:flex;gap:16px;align-items:flex-start}.who p{margin:.3em 0 0}
.ebk[hidden]{display:none}
.ebk{position:fixed;z-index:20;left:0;right:0;bottom:0;padding:10px;transform:translateY(110%);transition:transform .25s}.ebk.on{transform:none}
.ebkc{position:relative;max-width:560px;margin:0 auto;background:#0e0b06;border:1px solid var(--ac);border-radius:14px;padding:14px 44px 14px 16px;box-shadow:0 -8px 30px #000c;display:grid;gap:4px}
.ebkc strong{font-family:"Bebas Neue",Impact,sans-serif;font-weight:400;font-size:26px;color:var(--ac);line-height:1}.ebkc p{margin:0;font-size:14px;color:var(--mut);line-height:1.45}.ebkc .btn{margin-top:6px;text-align:center}
.ebkx{position:absolute;top:6px;right:6px;width:36px;height:36px;border:0;background:none;color:#aaa;font-size:24px;cursor:pointer}
@media(min-width:901px) and (pointer:fine){.ebk{inset:0;display:grid;place-items:center;background:#000b;padding:20px;transform:none;opacity:0;transition:opacity .25s}.ebk.on{opacity:1}.ebkc{padding:30px 34px;gap:8px}.ebkc strong{font-size:40px}.ebkc p{font-size:16px}}
.calc{display:grid;gap:14px;grid-template-columns:repeat(auto-fit,minmax(180px,1fr));background:var(--card);border:1px solid var(--line);border-radius:14px;padding:20px;margin:20px 0}
.calc label{display:flex;flex-direction:column;gap:6px;font-size:15px;color:var(--mut)}
.calc input,.calc select{font:inherit;font-size:17px;padding:12px;border-radius:10px;border:1px solid var(--line);background:#000;color:#fff;min-height:48px}
.out{border:1px solid var(--ac);border-radius:14px;padding:20px;margin:20px 0;background:var(--card)}.out b{color:var(--ac);font-size:28px;font-family:"Bebas Neue",Impact,sans-serif;letter-spacing:.02em}
.grid,.src,.faq,footer{content-visibility:auto;contain-intrinsic-size:auto 600px}
@media(max-width:640px){.st,.st tbody,.st tr,.st td{display:block}.st thead{display:none}.st tr{border:1px solid var(--line);border-radius:14px;background:var(--card);padding:14px 16px;margin-bottom:12px}
article .st td{border:0;padding:0}.st td:nth-child(1){font-size:18px;font-weight:700}.st td:nth-child(1) a{display:block;padding:4px 0}.st td:nth-child(2),.st td:nth-child(4){font-size:13px;color:var(--mut)}.st td:nth-child(3){padding:4px 0 6px}.st td:nth-child(4)::before{content:"Conferido em "}}
@media(max-width:640px){body{font-size:16.5px}.w{padding:0 16px}.hero{padding:44px 0 30px}.hero p{font-size:18px}h2{font-size:30px}.box{padding:18px}}
@media(prefers-reduced-motion:reduce){*{transition:none!important}}
input[type=search]{width:100%;padding:14px 16px;border-radius:12px;border:1px solid var(--line);background:var(--card);color:#fff;font-size:17px}
footer{border-top:1px solid var(--line);margin-top:70px;padding:34px 0;color:var(--mut);font-size:14px}footer a{color:var(--mut);margin-right:14px;display:inline-block;padding:8px 0}
"""

GA_HEAD = (f'<script>window.dataLayer=window.dataLayer||[];function gtag(){{dataLayer.push(arguments)}}gtag("js",new Date());gtag("config","{e(GA_ID)}");'
           f'addEventListener("load",function(){{var s=document.createElement("script");s.async=1;s.src="https://www.googletagmanager.com/gtag/js?id={e(GA_ID)}";document.head.appendChild(s)}})</script>') if GA_ID else ""
AD_HEAD = ("<script>(function(){var d=0;function l(){if(d)return;d=1;var s=document.createElement('script');s.async=1;s.crossOrigin='anonymous';"
           f"s.src='https://pagead2.googlesyndication.com/pagead/js/adsbygoogle.js?client={e(ADSENSE)}';document.head.appendChild(s)}}"
           "function q(){window.requestIdleCallback?requestIdleCallback(l,{timeout:2000}):setTimeout(l,200)}"
           "['scroll','touchstart','mousemove','keydown'].forEach(function(t){addEventListener(t,q,{once:1,passive:1})});setTimeout(q,3500)})()</script>") if ADSENSE else ""
AD_SLOT = f'<div class="ad"><ins class="adsbygoogle" style="display:block" data-ad-client="{e(ADSENSE)}" data-ad-format="auto" data-full-width-responsive="true"></ins><script>(adsbygoogle=window.adsbygoogle||[]).push({{}});</script></div>' if ADSENSE else ""


EBOOK = (ROOT / "static/downloads/guia-peptideos.pdf").exists()  # isca só entra no ar quando o PDF estiver no repositório
EBOOK_BOX = ('<div class="box cta"><strong>Baixe grátis o Guia de Peptídeos</strong><p class="mut">O e-book do Luis Otávio com o que a ciência mostra sobre os principais peptídeos. Grátis, com download na hora.</p>'
             '<a class="btn" href="/guia-de-peptideos/">Quero o guia grátis</a></div>') if EBOOK else ""
# aviso do e-book: faixa no rodapé no celular (após metade da leitura), janela ao sair no computador; some por 7 dias ao fechar
EBOOK_POP = """<div id="ebk" class="ebk" hidden role="dialog" aria-modal="false" aria-labelledby="ebkt"><div class="ebkc"><button type="button" class="ebkx" aria-label="Fechar">×</button>
<span class="tag">E-book grátis</span><strong id="ebkt">Guia de Peptídeos</strong><p>O que a ciência mostra sobre 20 peptídeos e compostos, com referências. Download na hora.</p>
<a class="btn" href="/guia-de-peptideos/">Quero o guia grátis</a></div></div>
<script>(function(){var K="ebk",b=document.getElementById(K),now=Date.now(),v;try{v=localStorage.getItem(K)}catch(x){}
if(v==="done"||(v&&now-+v<6048e5))return;var shown=0;function show(){if(shown)return;shown=1;b.hidden=false;requestAnimationFrame(function(){b.classList.add("on")})}
function hide(){b.classList.remove("on");setTimeout(function(){b.hidden=true},250);try{localStorage.setItem(K,String(Date.now()))}catch(x){}}
b.querySelector(".ebkx").onclick=hide;b.onclick=function(e){if(e.target===b)hide()};document.addEventListener("keydown",function(e){if(e.key==="Escape"&&shown)hide()});
if(matchMedia("(min-width:901px) and (pointer:fine)").matches){setTimeout(function(){document.addEventListener("mouseout",function(e){if(!e.relatedTarget&&e.clientY<12)show()})},5000)}
else{addEventListener("scroll",function f(){var h=document.documentElement;if(h.scrollTop/(h.scrollHeight-h.clientHeight)>.5){show();removeEventListener("scroll",f)}},{passive:true})}})()</script>""" if EBOOK else ""
NEWS_BOX = (f'<div class="box cta"><strong>Receba a Caverna Biohacker no seu e-mail</strong><p class="mut">Um resumo semanal com os estudos que importam sobre peptídeos, hormônios, nootrópicos e longevidade. Grátis.</p>'
            f'<iframe id="nws" data-src="{NEWSLETTER}/embed" title="Assinar a newsletter" style="width:100%;height:150px;border:0;background:transparent" scrolling="no"></iframe>'
            f'<noscript><a class="btn" href="{NEWSLETTER}/subscribe">Assinar grátis</a></noscript></div>'
            '<script>(function(){var f=document.getElementById("nws");new IntersectionObserver(function(x,o){if(x.some(function(i){return i.isIntersecting})){o.disconnect();f.src=f.dataset.src}},{rootMargin:"300px"}).observe(f)})()</script>') if NEWSLETTER else ""


HUBS = []  # (url, título curto) dos guias, preenchido no build para o menu


def page(path, title, desc, body, ld=None, og_type="website", noindex=False, image=None):
    canon = SITE + path
    full_title = title if title == NAME or len(title) > 45 else f"{title} | {NAME}"  # Google corta perto de 60 caracteres
    lds = "".join(f'<script type="application/ld+json">{json.dumps(x, ensure_ascii=False)}</script>' for x in (ld or []))
    nav = "".join(f'<a href="/categoria/{k}/">{v[0]}</a>' for k, v in CATS.items())
    doc = f"""<!doctype html><html lang="pt-BR"><head><meta charset="utf-8">
<meta name="viewport" content="width=device-width,initial-scale=1">
<title>{e(full_title)}</title><meta name="description" content="{e(desc)}">
<link rel="canonical" href="{canon}">{'<meta name="robots" content="noindex">' if noindex else '<meta name="robots" content="index,follow,max-image-preview:large">'}
<meta property="og:site_name" content="{NAME}"><meta property="og:locale" content="pt_BR"><meta property="og:type" content="{og_type}">
<meta property="og:title" content="{e(title)}"><meta property="og:description" content="{e(desc)}"><meta property="og:url" content="{canon}">
<meta property="og:image" content="{image or SITE + "/og.png"}"><meta property="og:image:width" content="{1200 if image else 1200}"><meta property="og:image:height" content="{675 if image else 630}"><meta name="twitter:card" content="summary_large_image">
<meta name="theme-color" content="#000000"><link rel="manifest" href="/manifest.webmanifest"><link rel="icon" href="/favicon.ico?v=2" sizes="48x48"><link rel="icon" href="/favicon.svg?v=2" type="image/svg+xml"><link rel="apple-touch-icon" href="/apple-touch-icon.png?v=2">
<link rel="alternate" type="application/rss+xml" title="{NAME}" href="{SITE}/feed.xml">
<link rel="preload" href="/fonts/bebas-neue.woff2" as="font" type="font/woff2" crossorigin><link rel="preload" href="/fonts/barlow-400.woff2" as="font" type="font/woff2" crossorigin><style>{CSS}{figuras.CSS if 'class="fg"' in body else ""}</style><script type="speculationrules">{{"prefetch":[{{"where":{{"href_matches":"/*"}},"eagerness":"moderate"}}]}}</script>{GA_HEAD}{'' if noindex or path == '/guia-de-peptideos/' else AD_HEAD}{lds}</head><body>
<svg width="0" height="0" style="position:absolute" aria-hidden="true"><defs><linearGradient id="lgg" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#ffe27a"/><stop offset="1" stop-color="#f0a800"/></linearGradient><symbol id="lg" viewBox="0 0 64 64"><rect width="64" height="64" rx="14" fill="#0b0904"/><path d="M5 55 23 17l8 11 9-16 19 43z" fill="url(#lgg)"/><path d="M21 55V45a11 11 0 0 1 22 0v10z" fill="#0b0904"/><path d="M34.5 36 26 47.5h5.5L29 56l9.5-12.5H33z" fill="#ffd84d"/></symbol></defs></svg>
<header><div class="w"><a class="logo" href="/" aria-label="Caverna Biohacker, início"><svg width="30" height="30" viewBox="0 0 64 64" aria-hidden="true"><use href="#lg"/></svg><span>Caverna <b>Biohacker</b></span></a><nav class="nv" aria-label="Menu principal"><a href="/biblioteca/">Biblioteca</a><details class="dd"><summary>Categorias</summary><div>{nav}</div></details><details class="dd"><summary>Guias</summary><div>{"".join(f'<a href="{u}">{e(t)}</a>' for u, t in HUBS)}<a href="/status-anvisa/">Status na Anvisa</a><a href="/glossario/">Glossário</a></div></details><a href="/ferramentas/">Ferramentas</a><a href="/sobre/">Sobre o autor</a></nav><div class="hr"><a class="ib" href="/busca/" aria-label="Buscar na biblioteca"><svg width="19" height="19" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.2" stroke-linecap="round"><circle cx="11" cy="11" r="7"/><path d="m20 20-3.5-3.5"/></svg></a><a class="btn sm" href="{CTA_URL}" target="_blank" rel="noopener">Consultoria</a><details class="mn"><summary class="ib" aria-label="Abrir menu"><svg width="20" height="20" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.2" stroke-linecap="round"><path d="M4 7h16M4 12h16M4 17h16"/></svg></summary><div><a href="/biblioteca/">Biblioteca de A a Z</a><small>Categorias</small>{nav}<small>Mais</small>{"".join(f'<a href="{u}">Guia: {e(t.split(":")[0].lower())}</a>' for u, t in HUBS)}<a href="/ferramentas/">Ferramentas</a><a href="/glossario/">Glossário</a><a href="/canais/">Canais</a><a href="/sobre/">Sobre o autor</a><a class="btn" href="{CTA_URL}" target="_blank" rel="noopener" style="text-align:center;margin-top:14px">Consultoria LC TEAM</a></div></details></div></div></header><script>document.addEventListener("click",e=>document.querySelectorAll("header details[open]").forEach(d=>d.contains(e.target)||d.removeAttribute("open")))</script>
<main>{body}</main>{EBOOK_POP if path == "/" or (path.startswith(("/biblioteca/", "/guia/")) and path != "/biblioteca/") else ""}
<footer><div class="w"><p><a href="/status-anvisa/">Status na Anvisa</a><a href="/glossario/">Glossário</a><a href="/canais/">Canais e consultoria</a><a href="/sobre/">Sobre o autor</a><a href="/aviso-medico/">Aviso médico</a><a href="/privacidade/">Privacidade</a><a href="/feed.xml">RSS</a><button id="push-btn" type="button" hidden style="background:none;border:0;color:inherit;font:inherit;cursor:pointer;padding:8px 0;margin-right:14px;text-decoration:underline">Receber aviso de novos artigos</button><a href="/sitemap.xml">Sitemap</a></p>
<p>© {date.today().year} {NAME}. Conteúdo educativo; não substitui consulta com médico. Não vendemos nem indicamos onde comprar substâncias.</p></div></footer>
<script src="/push.js" defer></script></body></html>"""
    dest = OUT / path.lstrip("/") / "index.html" if path.endswith("/") else OUT / path.lstrip("/")
    dest.parent.mkdir(parents=True, exist_ok=True)
    dest.write_text(doc, encoding="utf-8")


TOOL_HINTS = (  # (palavras no tema do artigo, slug da ferramenta, chamada)
    (("canetas emagrecedoras", "glp-1", "mounjaro", "ozempic"),
     "calculadora-perda-de-peso-canetas", "Quantos quilos cada caneta fez perder nos estudos, no seu peso"),
    (("obesidade", "emagrecimento", "gordura corporal", "jejum"),
     "calculadora-de-imc-e-gordura", "Calcule seu IMC e seu percentual de gordura"),
    (("massa magra", "músculo", "musculação", "proteína", "sarcopenia", "treino"),
     "calculadora-de-proteina", "Calcule quanta proteína você precisa por dia"),
    (("metabolismo", "gasto energético", "lipólise", "déficit", "calorias", "tireoide"),
     "calculadora-de-gasto-calorico", "Calcule seu gasto calórico e suas calorias do dia"),
    (("hidratação", "creatina", "eletrólitos", "sauna", "calor"),
     "calculadora-de-agua", "Calcule quanta água beber por dia"),
)


def tool_html(p, tools):
    """Sugere a calculadora que combina com o tema do artigo (a 1ª regra que casar)."""
    alvo = " ".join(p["tags"] + [p["title"], p["category"]]).lower()
    # mais palavras em comum ganha; empate decidido pelo slug, para não repetir sempre a mesma
    ranked = sorted(((sum(k in alvo for k in chaves), -(sum(map(ord, p["slug"])) + i) % 4, chaves, slug, chamada)
                     for i, (chaves, slug, chamada) in enumerate(TOOL_HINTS)), reverse=True)
    for pontos, _, chaves, slug, chamada in ranked:
        if pontos and any(t["slug"] == slug for t in tools):
            t = next(t for t in tools if t["slug"] == slug)
            return (f'<div class="box cta"><span class="tag">Ferramenta grátis</span><strong>{e(chamada)}</strong>'
                    f'<p class="mut">{e(t["description"])}</p><a class="btn" href="{t["url"]}">Abrir a {e(t["title"][0].lower() + t["title"].split(":")[0][1:])}</a></div>')
    return ""


def alunos_html():
    """Carrossel de antes e depois: usa o que estiver em static/img/alunos/ (vazio = seção some)."""
    fs = sorted(f.name for f in (ROOT / "static/img/alunos").glob("*") if f.suffix.lower() in (".jpg", ".jpeg", ".png", ".webp"))
    if not fs:
        return ""
    imgs = "".join(f'<img src="/img/alunos/{e(f)}" alt="Antes e depois de aluno do Protocolo Prime" loading="lazy" decoding="async">' for f in fs)
    return (f'<h2 id="evolucoes">Evoluções reais dos meus alunos</h2><div class="sld">'
            f'<div class="sldt" id="sldt">{imgs}</div>'
            '<button class="sldb p" type="button" aria-label="Anterior" onclick="sldg(-1)">‹</button>'
            '<button class="sldb n" type="button" aria-label="Próximo" onclick="sldg(1)">›</button></div>'
            '<script>function sldg(d){var t=document.getElementById("sldt");t.scrollBy({left:d*(t.firstElementChild.offsetWidth+12),behavior:"smooth"})}</script>'
            '<p class="mut sm">Resultados individuais, obtidos com acompanhamento. Não são promessa de resultado.</p>')


def video_html(p):
    """Player leve: só a miniatura carrega; o YouTube entra no clique (não pesa no celular)."""
    v = p.get("video")
    if not v:
        return "", []
    h = (f'<h2 id="video">Assista: {e(v["title"])}</h2><button class="yt" type="button" aria-label="Assistir ao vídeo: {e(v["title"])}" '
         f'onclick="this.outerHTML=\'<iframe src=&quot;https://www.youtube-nocookie.com/embed/{v["id"]}?autoplay=1&quot; title=&quot;{e(v["title"])}&quot; allow=&quot;autoplay; encrypted-media; picture-in-picture&quot; allowfullscreen class=&quot;yt&quot;></iframe>\'">'
         f'<img src="https://i.ytimg.com/vi/{v["id"]}/hqdefault.jpg" alt="" width="480" height="360" loading="lazy" decoding="async"><span>▶</span></button>'
         f'<p class="mut sm">Mais vídeos no <a href="https://www.youtube.com/@luisotavioprime" target="_blank" rel="noopener">canal @luisotavioprime</a>.</p>')
    ld = {"@context": "https://schema.org", "@type": "VideoObject", "name": v["title"], "description": p["description"],
          "thumbnailUrl": f"https://i.ytimg.com/vi/{v['id']}/hqdefault.jpg", "uploadDate": v["date"],
          "embedUrl": f"https://www.youtube.com/embed/{v['id']}", "contentUrl": f"https://www.youtube.com/watch?v={v['id']}"}
    return h, [ld]


def card(p):
    return f'<a class="card" href="{p["url"]}"><span class="tag">{CATS[p["category"]][0]}</span><h3>{e(p["title"])}</h3><p>{e(p["description"])}</p></a>'


def crumbs(*items):
    links = " › ".join(f'<a href="{u}">{e(n)}</a>' if u else e(n) for n, u in items)
    ld = {"@context": "https://schema.org", "@type": "BreadcrumbList", "itemListElement": [
        {"@type": "ListItem", "position": i + 1, "name": n, **({"item": SITE + u} if u else {})} for i, (n, u) in enumerate(items)]}
    return f'<div class="crumbs">{links}</div>', ld


def cover(p):
    """Capa 1200x675 (Google Discover/Imagens e compartilhamento) em JPG e WebP."""
    W, H = 1200, 675
    g = Image.new("L", (60, 34))
    g.putdata([max(0, int(255 * (1 - ((x - 30) / 33) ** 2 - (y / 30) ** 2))) for y in range(34) for x in range(60)])
    glow = g.resize((W, H), Image.BICUBIC)
    im = Image.composite(Image.new("RGB", (W, H), (52, 35, 6)), Image.new("RGB", (W, H), (0, 0, 0)), glow)
    d = ImageDraw.Draw(im)
    F = lambda f, n: ImageFont.truetype(str(ROOT / "assets" / f), n)
    gold, mut = (255, 194, 26), (168, 159, 140)
    # marca: montanha, caverna e raio (mesmo desenho do favicon, escala 1)
    ox, oy, k = 70, 52, 0.95
    P = lambda pts: [(ox + x * k, oy + y * k) for x, y in pts]
    d.rounded_rectangle([ox, oy, ox + 64 * k, oy + 64 * k], 13, fill=(11, 9, 4))
    d.polygon(P([(5, 55), (23, 17), (31, 28), (40, 12), (59, 55)]), fill=gold)
    d.rectangle([ox + 21 * k, oy + 45 * k, ox + 43 * k, oy + 55 * k], fill=(11, 9, 4))
    d.ellipse([ox + 21 * k, oy + 34 * k, ox + 43 * k, oy + 56 * k], fill=(11, 9, 4))
    d.polygon(P([(34.5, 36), (26, 47.5), (31.5, 47.5), (29, 56), (38.5, 43.5), (33, 43.5)]), fill=(255, 216, 77))
    d.text((ox + 82, oy + 14), "CAVERNA", font=F("Barlow-Bold.ttf", 30), fill="white")
    d.text((ox + 82 + d.textlength("CAVERNA ", font=F("Barlow-Bold.ttf", 30)), oy + 14), "BIOHACKER", font=F("Barlow-Bold.ttf", 30), fill=gold)
    d.text((70, 170), p["kicker"].upper(), font=F("Barlow-Bold.ttf", 28), fill=gold)
    words = p["title"].upper().split()
    for size in (118, 104, 92, 80, 70, 62):
        f = F("BebasNeue.ttf", size); lines = [""]
        for w_ in words:
            t = (lines[-1] + " " + w_).strip()
            if d.textlength(t, font=f) <= W - 140: lines[-1] = t
            else: lines.append(w_)
        if len(lines) * size * 0.98 <= 390: break
    y = 215
    for ln in lines:
        d.text((70, y), ln, font=f, fill="white"); y += int(size * 0.98)
    d.text((70, H - 62), "Por Luis Otávio · Referências científicas no artigo", font=F("Barlow-Bold.ttf", 24), fill=mut)
    d.rectangle([0, H - 8, W, H], fill=gold)
    out = OUT / "img"; out.mkdir(exist_ok=True)
    im.save(out / f"{p['slug']}.jpg", quality=82, optimize=True, progressive=True)
    im.resize((800, 450), Image.LANCZOS).save(out / f"{p['slug']}.webp", quality=78)
    return f"{SITE}/img/{p['slug']}.jpg"


PERSON = {"@type": "Person", **AUTHOR, "jobTitle": "Mentor de performance humana"}


def build():
    posts = sorted((parse(p) for p in (ROOT / "content/posts").glob("*.md")), key=lambda p: (p["updated"], p["date"]), reverse=True)
    slugs = [p["slug"] for p in posts]
    assert len(slugs) == len(set(slugs)), "slug duplicado"
    # link para verbete ainda não publicado vira texto; vira link sozinho quando o verbete sair
    for p in posts:
        p["html"] = re.sub(r'<a href="/biblioteca/([^/"]+)/">(.*?)</a>', lambda m: m.group(0) if m.group(1) in slugs else m.group(2), p["html"])
    hubs = []
    for f in sorted((ROOT / "content/hubs").glob("*.md")):
        h = parse(f, hub=True)
        h["posts"] = [p for p in posts if set(p["tags"]) & set(h["tags"])]
        h["html"] = re.sub(r'<a href="/biblioteca/([^/"]+)/">(.*?)</a>', lambda m: m.group(0) if m.group(1) in slugs else m.group(2), h["html"])
        hubs.append(h)
    for p in posts:
        p["hubs"] = [h for h in hubs if p in h["posts"]]
    tools = [parse(f, tool=True) for f in sorted((ROOT / "content/tools").glob("*.md"))]
    HUBS[:] = [(h["url"], h["title"].split(":")[0]) for h in hubs]
    if OUT.exists():
        shutil.rmtree(OUT)
    shutil.copytree(ROOT / "static", OUT)

    # artigos
    for p in posts:
        cname = CATS[p["category"]][0]
        p["kicker"] = cname
        img = cover(p)
        cr, cr_ld = crumbs(("Início", "/"), (cname, f"/categoria/{p['category']}/"), (p["title"], None))
        rel = sorted((q for q in posts if q is not p),
                     key=lambda q: (q["category"] == p["category"]) * 2 + len(set(q["tags"]) & set(p["tags"])), reverse=True)[:4]
        faq_html = ""
        lds = [cr_ld, {"@context": "https://schema.org", "@type": "Article", "headline": p["title"], "description": p["description"],
                       "datePublished": p["date"], "dateModified": p["updated"], "inLanguage": "pt-BR", "author": PERSON,
                       "publisher": {"@type": "Organization", "name": NAME, "logo": {"@type": "ImageObject", "url": f"{SITE}/favicon.svg"}},
                       "mainEntityOfPage": SITE + p["url"], "image": [img], "articleSection": cname, "keywords": ", ".join(p["tags"])}]
        if p["faq"]:
            faq_html = '<h2 id="perguntas-frequentes">Perguntas frequentes</h2><dl class="faq">' + "".join(
                f"<dt>{e(q)}</dt><dd>{e(a)}</dd>" for q, a in p["faq"]) + "</dl>"
            lds.append({"@context": "https://schema.org", "@type": "FAQPage", "mainEntity": [
                {"@type": "Question", "name": q, "acceptedAnswer": {"@type": "Answer", "text": a}} for q, a in p["faq"]]})
        src_html = ""
        if p["source"]:
            items = "".join(f'<li>{e(s[0])}{f" — <a href=\"{e(s[1])}\" rel=\"nofollow noopener\" target=\"_blank\">link</a>" if len(s) > 1 else ""}</li>' for s in p["source"])
            src_html = f'<h2 id="referencias">Referências</h2><ol class="src">{items}</ol>'
        # anúncio no meio do texto: depois do 2º h2
        parts = p["html"].split("<h2", 3)
        body_html = "<h2".join(parts[:3]) + AD_SLOT + "<h2" + "<h2".join(parts[3:]) if len(parts) > 3 else p["html"] + AD_SLOT
        body = f"""<div class="w r">{cr}<article><span class="tag">{cname}</span><h1>{e(p['title'])}</h1>
<p class="mut sm">Por <a href="/sobre/" rel="author">Luis Otávio</a> · Atualizado em <time datetime="{p['updated']}">{fmt_date(p['updated'])}</time> · {p['minutes']} min de leitura</p>
<div class="box warn sm">Conteúdo educativo. Nada aqui é prescrição: qualquer substância deve ser avaliada por um médico com seus exames. <a href="/aviso-medico/">Leia o aviso médico</a>.</div>
{f'<div class="box cta"><strong>Resposta rápida</strong><p style="margin:.4em 0 0">{e(p["resumo"])}</p></div>' if p.get("resumo") else ''}
<nav class="toc" aria-label="Sumário"><strong>Neste artigo</strong>{p['toc']}</nav>
<picture><source srcset="/img/{p['slug']}.webp" type="image/webp"><img src="/img/{p['slug']}.jpg" alt="{e(p['title'])}" width="1200" height="675" loading="lazy" decoding="async" style="width:100%;height:auto;border-radius:14px;border:1px solid var(--line)"></picture>
{''.join(f'<div class="box sm">Este artigo faz parte do <a href="{h["url"]}"><strong>{e(h["title"])}</strong></a>.</div>' for h in p["hubs"])}{body_html}{video_html(p)[0]}{faq_html}{tool_html(p, tools)}{EBOOK_BOX}{NEWS_BOX}
<div class="box cta"><strong>Quer aplicar isso no seu corpo com acompanhamento?</strong><p class="mut">No Protocolo Prime eu organizo sono, dieta, treino e suplementação a partir dos seus exames e da sua rotina — com a parte médica sempre com médico.</p><a class="btn" href="{CTA_URL}" rel="noopener" target="_blank">Conhecer a consultoria LC TEAM</a></div>
{src_html}\n<p class="mut sm">Temas: {' · '.join(f'<a href="/tema/{slugify(t)}/">{e(t)}</a>' if sum(slugify(t) in map(slugify, q['tags']) for q in posts) > 1 else e(t) for t in p['tags'])}</p>{historico(ROOT / "content/posts" / (p["slug"] + ".md"))}</article>
{'<h2>Continue na biblioteca</h2><div class="grid">' + ''.join(card(q) for q in rel) + '</div>' if rel else ''}</div>"""
        page(p["url"], p["title"], p["description"], body, lds + video_html(p)[1], og_type="article", image=img)

    for h in hubs:
        h["kicker"] = "Guia completo"
        himg = cover(h)
        cr, cr_ld = crumbs(("Início", "/"), ("Guias", None), (h["title"], None))
        inner = "".join(card(p) for p in sorted(h["posts"], key=lambda p: p["title"].lower())) or '<p class="mut">Os primeiros artigos deste guia estão chegando.</p>'
        page(h["url"], h["title"], h["description"], f"""<div class="w r">{cr}<article><span class="tag">Guia completo</span><h1>{e(h['title'])}</h1>
<p class="mut sm">Por <a href="/sobre/" rel="author">Luis Otávio</a> · Atualizado em <time datetime="{h['updated']}">{fmt_date(h['updated'])}</time></p>
<nav class="toc" aria-label="Sumário"><strong>Neste guia</strong>{h['toc']}</nav>{h['html']}{video_html(h)[0]}</article></div>
<div class="w"><h2 id="todos-os-artigos">Todos os artigos do guia ({len(h['posts'])})</h2><div class="grid">{inner}</div>{NEWS_BOX}</div>""",
             [cr_ld, {"@context": "https://schema.org", "@type": "Article", "headline": h["title"], "description": h["description"], "datePublished": h["date"],
                      "dateModified": h["updated"], "inLanguage": "pt-BR", "author": PERSON, "mainEntityOfPage": SITE + h["url"], "image": [himg]},
              *video_html(h)[1], {"@context": "https://schema.org", "@type": "ItemList", "itemListElement": [{"@type": "ListItem", "position": i + 1, "url": SITE + p["url"]} for i, p in enumerate(h["posts"])]}],
             og_type="article", image=himg)

    for t in tools:
        cr, cr_ld = crumbs(("Início", "/"), ("Ferramentas", "/ferramentas/"), (t["title"], None))
        lds = [cr_ld, {"@context": "https://schema.org", "@type": "WebApplication", "name": t["title"], "description": t["description"], "url": SITE + t["url"],
                       "applicationCategory": "HealthApplication", "operatingSystem": "Web", "inLanguage": "pt-BR", "offers": {"@type": "Offer", "price": "0", "priceCurrency": "BRL"}, "author": PERSON}]
        faq_html = ""
        if t["faq"]:
            faq_html = '<h2 id="perguntas-frequentes">Perguntas frequentes</h2><dl class="faq">' + "".join(f"<dt>{e(q)}</dt><dd>{e(a)}</dd>" for q, a in t["faq"]) + "</dl>"
            lds.append({"@context": "https://schema.org", "@type": "FAQPage", "mainEntity": [{"@type": "Question", "name": q, "acceptedAnswer": {"@type": "Answer", "text": a}} for q, a in t["faq"]]})
        src = "".join(f"<li>{e(x[0])}</li>" for x in t["source"])
        page(t["url"], t["title"], t["description"], f"""<div class="w r">{cr}<article><span class="tag">Ferramenta grátis</span><h1>{e(t['title'])}</h1>{t['html']}{faq_html}
<div class="box cta"><strong>Quer o plano montado para você?</strong><p class="mut">Na consultoria LC TEAM eu ajusto calorias, proteína, treino e suplementação a partir dos seus exames e da sua rotina.</p><a class="btn" href="{CTA_URL}" rel="noopener" target="_blank">Conhecer a consultoria LC TEAM</a></div>
{f'<h2 id="referencias">Referências</h2><ol class="src">{src}</ol>' if src else ''}{EBOOK_BOX}{NEWS_BOX}</article></div>""", lds)
    cr, cr_ld = crumbs(("Início", "/"), ("Ferramentas", None))
    page("/ferramentas/", "Ferramentas e calculadoras grátis", "Calculadoras grátis de proteína, gasto calórico, IMC, percentual de gordura e água, baseadas em equações validadas.",
         f'<div class="w">{cr}<h1>Ferramentas grátis</h1><p class="mut">Calculadoras rápidas, baseadas nas equações usadas em estudos.</p><div class="grid">'
         + "".join(f'<a class="card" href="{t["url"]}"><span class="tag">Ferramenta</span><h3>{e(t["title"])}</h3><p>{e(t["description"])}</p></a>' for t in tools) + "</div></div>", [cr_ld])

    # categorias
    for k, (cname, cdesc) in CATS.items():
        items = [p for p in posts if p["category"] == k]
        cr, cr_ld = crumbs(("Início", "/"), (cname, None))
        inner = "".join(card(p) for p in items) or '<p class="mut">Novos verbetes chegando em breve.</p>'
        page(f"/categoria/{k}/", f"{cname}: guia completo", cdesc,
             f'<div class="w">{cr}<h1>{cname}</h1><p class="mut">{cdesc}</p><div class="grid">{inner}</div></div>',
             [cr_ld, {"@context": "https://schema.org", "@type": "CollectionPage", "name": cname, "description": cdesc, "url": f"{SITE}/categoria/{k}/"}])

    # biblioteca A-Z
    az = sorted(posts, key=lambda p: p["title"].lower())
    cr, cr_ld = crumbs(("Início", "/"), ("Biblioteca", None))
    page("/biblioteca/", "Biblioteca de A a Z", f"Todos os {len(posts)} verbetes da {NAME}: peptídeos, fármacos, nootrópicos, hormônios e aprimoramento humano.",
         f'<div class="w">{cr}<h1>Biblioteca de A a Z</h1><p class="mut">{len(posts)} verbetes, atualizados continuamente. Dúvida num termo? Veja o <a href="/glossario/">glossário</a>.</p><div class="grid">{"".join(card(p) for p in az)}</div></div>', [cr_ld])

    # home
    vids = json.loads((ROOT / "content/videos.json").read_text(encoding="utf-8"))  # atualizado por videos.py
    vids_html = ("<h2>No canal do Luis</h2><div class=\"grid\">" + "".join(
        f'<a class="card" href="https://www.youtube.com/watch?v={e(v["id"])}" target="_blank" rel="noopener">'
        f'<img src="https://i.ytimg.com/vi/{e(v["id"])}/mqdefault.jpg" alt="" width="320" height="180" loading="lazy" decoding="async" '
        'style="width:100%;height:auto;border-radius:10px;margin-bottom:10px">'
        f'<span class="tag">YouTube</span><h3>{e(v["title"])}</h3></a>' for v in vids)
        + '</div><p class="mut sm"><a href="/canais/">Ver todos os canais do Luis</a></p>') if vids else ""
    cats_html = "".join(f'<a class="card" href="/categoria/{k}/"><h3>{v[0]}</h3><p>{v[1]}</p><p class="sm" style="margin-top:8px">{sum(p["category"] == k for p in posts)} verbetes →</p></a>' for k, v in CATS.items())
    page("/", NAME, f"{TAGLINE}. Mecanismos, estudos, riscos e status na Anvisa, sem achismo e sem enrolação.",
         f'<section class="hero"><div class="w"><span class="tag">Biblioteca de aprimoramento humano</span><h1>{TAGLINE}.</h1><p>Mecanismo, evidência científica, riscos e status legal no Brasil, sem achismo e sem enrolação. O lugar onde a ciência e a prática se encontram.</p><a class="btn" href="/biblioteca/">Abrir a biblioteca</a></div></section>'
         f'<div class="w">{vids_html}<h2>Categorias</h2><div class="grid">{cats_html}</div>{('<h2>Guias completos</h2><div class="grid">' + ''.join(f'<a class="card" href="{h["url"]}"><span class="tag">Guia completo</span><h3>{e(h["title"])}</h3><p>{e(h["description"])}</p></a>' for h in hubs) + '</div>') if hubs else ''}<h2>Atualizados recentemente</h2><div class="grid">{"".join(card(p) for p in posts[:9])}</div>{NEWS_BOX}</div>',
         [{"@context": "https://schema.org", "@type": "WebSite", "name": NAME, "url": SITE + "/", "inLanguage": "pt-BR",
           "potentialAction": {"@type": "SearchAction", "target": f"{SITE}/busca/?q={{q}}", "query-input": "required name=q"}},
          {"@context": "https://schema.org", "@type": "Organization", "name": NAME, "url": SITE + "/", "logo": f"{SITE}/favicon.svg", "founder": PERSON}])

    # páginas fixas
    for slug, title, desc in (("glossario", "Glossário de aprimoramento humano", "Glossário com os termos de peptídeos, hormônios, nootrópicos e metabolismo explicados de forma simples: GLP-1, IGF-1, meia-vida, ApoB e mais."),
                              ("canais", "Canais e consultoria", "YouTube, Instagram e consultoria Protocolo Prime de Luis Otávio, autor da Caverna Biohacker."),
                              ("sobre", "Sobre o autor", "Quem é Luis Otávio, mentor de performance humana por trás da Caverna Biohacker e do Protocolo Prime."),
                              ("aviso-medico", "Aviso médico", "Limites do conteúdo da Caverna Biohacker: informação educativa, não prescrição."),
                              ("privacidade", "Política de privacidade", "Como a Caverna Biohacker trata dados, cookies e anúncios.")):
        md = markdown.markdown((ROOT / f"content/pages/{slug}.md").read_text(encoding="utf-8"), extensions=["attr_list", "toc"])
        cr, cr_ld = crumbs(("Início", "/"), (title, None))
        lds = [cr_ld] + ([{"@context": "https://schema.org", "@type": "ProfilePage", "mainEntity": PERSON}] if slug == "sobre" else [])
        if slug == "glossario":
            terms = re.findall(r'<h2 id="([^"]+)">(.*?)</h2>\s*<p>(.*?)</p>', md, re.S)
            lds.append({"@context": "https://schema.org", "@type": "DefinedTermSet", "name": title, "hasDefinedTerm": [
                {"@type": "DefinedTerm", "name": html.unescape(n), "description": re.sub(r"<[^>]+>", "", html.unescape(d)), "url": f"{SITE}/glossario/#{i}"} for i, n, d in terms]})
        md = md.replace("<p>{alunos}</p>", alunos_html()) if slug == "sobre" else md
        page(f"/{slug}/", title, desc, f'<div class="w r">{cr}<article><h1>{title}</h1>{md}</article></div>', lds)

    extra_urls = []
    # páginas por tema (tags com 2 ou mais verbetes)
    temas = {}
    for q in posts:
        for t in q["tags"]:
            temas.setdefault(slugify(t), {"nome": t, "posts": []})["posts"].append(q)
    for sl, t in sorted(temas.items()):
        if len(t["posts"]) < 2:
            continue
        cr, cr_ld = crumbs(("Início", "/"), ("Biblioteca", "/biblioteca/"), (t["nome"], None))
        page(f"/tema/{sl}/", f"{t['nome'].capitalize()}: todos os verbetes",
             f"Todos os verbetes da {NAME} sobre {t['nome']}: mecanismo, estudos, riscos e status no Brasil.",
             f'<div class="w">{cr}<h1>{e(t["nome"].capitalize())}</h1>'
             f'<p class="mut">{len(t["posts"])} verbetes sobre {e(t["nome"])}, com estudos e status regulatório conferidos.</p>'
             f'<div class="grid">{"".join(card(q) for q in t["posts"])}</div>{NEWS_BOX}</div>', [cr_ld])
        extra_urls.append((f"/tema/{sl}/", max(q["updated"] for q in t["posts"])))

    # status na Anvisa: tabela viva, montada pelo campo status: dos verbetes
    com_status = [q for q in posts if q.get("status")]
    if com_status:
        linhas = "".join(
            f'<tr><td><a href="{q["url"]}">{e(q["title"].split(":")[0])}</a></td><td>{e(CATS[q["category"]][0])}</td>'
            f'<td>{e(q["status"])}</td><td><time datetime="{q["updated"]}">{fmt_date(q["updated"])}</time></td></tr>'
            for q in sorted(com_status, key=lambda q: q["title"].lower()))
        cr, cr_ld = crumbs(("Início", "/"), ("Status na Anvisa", None))
        page("/status-anvisa/", "Status na Anvisa: o que é aprovado e o que é irregular no Brasil",
             "Tabela atualizada do status na Anvisa de peptídeos, canetas emagrecedoras, nootrópicos e hormônios: o que tem registro, o que não tem e o que é proibido.",
             f'<div class="w r">{cr}<article><h1>Status na Anvisa</h1>'
             '<p class="mut">O que cada substância da biblioteca é hoje perante a Anvisa. Conferimos a cada atualização do verbete; '
             'a coluna da direita mostra a data da última checagem. Registro pode mudar: clique no verbete para ver a fonte.</p>'
             '<div class="box warn sm">Produto sem registro na Anvisa não tem garantia de identidade, pureza ou segurança, e não pode ser vendido no Brasil. '
             'Nada aqui é indicação de uso: medicamento e hormônio exigem prescrição médica.</div>'
             '<table class="st"><thead><tr><th>Substância</th><th>Categoria</th><th>Status no Brasil</th><th>Conferido em</th></tr></thead>'
             f'<tbody>{linhas}</tbody></table>{EBOOK_BOX}{NEWS_BOX}</article></div>', [cr_ld])
        extra_urls.append(("/status-anvisa/", max(q["updated"] for q in com_status)))

    # busca
    (OUT / "search.json").write_text(json.dumps([{"t": p["title"], "d": p["description"], "u": p["url"], "c": CATS[p["category"]][0], "k": " ".join(p["tags"])} for p in posts], ensure_ascii=False), encoding="utf-8")
    page("/busca/", "Buscar na biblioteca", f"Busque qualquer substância na {NAME}.", """<div class="w r"><h1>Buscar</h1>
<input type="search" id="q" placeholder="Ex.: retatrutida, testosterona, modafinil" aria-label="Buscar" autofocus><div class="grid" id="res"></div></div>
<script>const n=s=>s.normalize('NFD').replace(/[\\u0300-\\u036f]/g,'').toLowerCase();let D=[];const q=document.getElementById('q'),r=document.getElementById('res');
const h=s=>s.replace(/[&<>"]/g,c=>({'&':'&amp;','<':'&lt;','>':'&gt;','"':'&quot;'}[c]));
function go(){const t=n(q.value.trim());r.innerHTML=D.filter(p=>!t||n(p.t+' '+p.d+' '+p.k+' '+p.c).includes(t)).map(p=>`<a class="card" href="${p.u}"><span class="tag">${h(p.c)}</span><h3>${h(p.t)}</h3><p>${h(p.d)}</p></a>`).join('')||'<p class="mut">Nada encontrado ainda.</p>'}
fetch('/search.json').then(x=>x.json()).then(d=>{D=d;q.value=new URLSearchParams(location.search).get('q')||'';go()});q.oninput=go;</script>""", noindex=True)
    page("/404.html", "Página não encontrada", "Esta página não existe.", '<div class="w r"><h1>Página não encontrada</h1><p><a href="/busca/">Busque na biblioteca</a> ou volte ao <a href="/">início</a>.</p></div>', noindex=True)

    # sitemap, feed, robots
    today = date.today().isoformat()
    urls = extra_urls + [("/", posts[0]["updated"] if posts else today), ("/biblioteca/", posts[0]["updated"] if posts else today), ("/sobre/", today), ("/canais/", today), ("/glossario/", today)]
    urls += [(f"/categoria/{k}/", max([p["updated"] for p in posts if p["category"] == k], default=today)) for k in CATS]
    urls += [(p["url"], p["updated"]) for p in posts]
    urls += [("/ferramentas/", today)] + [(t["url"], t["updated"]) for t in tools]
    urls += [(h["url"], max([h["updated"]] + [p["updated"] for p in h["posts"]])) for h in hubs]
    if EBOOK:
        page("/guia-de-peptideos/", "Guia de Peptídeos grátis", "Baixe grátis o Guia de Peptídeos do Luis Otávio: o que a ciência mostra sobre os principais peptídeos, em um e-book.", f"""<div class="w r"><span class="tag">E-book grátis</span><h1>Guia de Peptídeos</h1>
<p>O que a ciência mostra sobre os principais peptídeos, organizado em um e-book direto ao ponto. Preencha seus dados e o download libera na hora.</p>
<form class="calc" name="guia-peptideos" method="POST" action="/obrigado/" data-netlify="true" netlify-honeypot="bot-field">
<input type="hidden" name="form-name" value="guia-peptideos"><p hidden><label>Não preencha<input name="bot-field"></label></p>
<label>Nome<input name="nome" autocomplete="given-name" required></label>
<label>E-mail<input name="email" type="email" autocomplete="email" required></label>
<label>WhatsApp (com DDD)<input name="whatsapp" type="tel" inputmode="tel" autocomplete="tel" pattern="[0-9()+ -]{{10,20}}" required></label>
<label style="grid-column:1/-1;flex-direction:row;align-items:flex-start;gap:10px"><input type="checkbox" name="consentimento" value="sim" required style="min-height:auto;margin-top:5px;flex:none;width:20px;height:20px"><span>Aceito receber o guia e contatos da consultoria LC TEAM por e-mail e WhatsApp. Posso cancelar quando quiser. <a href="/privacidade/">Privacidade</a></span></label>
<button class="btn" type="submit" style="grid-column:1/-1;font:inherit;font-weight:700;cursor:pointer">Quero o guia grátis</button></form>
<p class="mut sm">Conteúdo educativo. Não substitui consulta médica.</p></div>""")
        page("/obrigado/", "Seu guia está pronto", "Download do Guia de Peptídeos.", f"""<div class="w r"><h1>Seu guia está pronto</h1><p>Obrigado! Clique abaixo para baixar. Em breve a equipe da LC TEAM entra em contato.</p>
<script>try{{localStorage.setItem("ebk","done")}}catch(x){{}}</script><a class="btn" href="/downloads/guia-peptideos.pdf" download>Baixar o Guia de Peptídeos (PDF)</a>
{NEWS_BOX}<div class="box cta"><strong>Quer aplicar com acompanhamento?</strong><p class="mut">Conheça a consultoria LC TEAM.</p><a class="btn" href="{CTA_URL}" rel="noopener" target="_blank">Conhecer a consultoria</a></div></div>""", noindex=True)
        urls.append(("/guia-de-peptideos/", today))

    (OUT / "sitemap.xml").write_text('<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">'
                                     + "".join(f"<url><loc>{SITE}{u}</loc><lastmod>{d}</lastmod></url>" for u, d in urls) + "</urlset>", encoding="utf-8")
    (OUT / "robots.txt").write_text(f"User-agent: *\nAllow: /\nDisallow: /busca/\n\nSitemap: {SITE}/sitemap.xml\n", encoding="utf-8")
    items = "".join(f"<item><title>{e(p['title'])}</title><link>{SITE}{p['url']}</link><guid>{SITE}{p['url']}</guid><pubDate>{format_datetime(datetime.fromisoformat(p['date']).replace(tzinfo=timezone.utc))}</pubDate><description>{e(p['description'])}</description></item>" for p in posts[:30])
    (OUT / "feed.xml").write_text(f'<?xml version="1.0" encoding="UTF-8"?><rss version="2.0"><channel><title>{NAME}</title><link>{SITE}/</link><description>{e(TAGLINE)}</description><language>pt-BR</language>{items}</channel></rss>', encoding="utf-8")
    if ADSENSE:
        (OUT / "ads.txt").write_text(f"google.com, {ADSENSE.replace('ca-', '')}, DIRECT, f08c47fec0942fa0\n", encoding="utf-8")
    # llms.txt: mapa do site para ChatGPT, Gemini, Perplexity e afins
    L = [f"# {NAME}", "", f"> {TAGLINE}. Conteúdo educativo em português do Brasil, escrito por Luis Otávio (graduado em Nutrição pela UFV, mentor de performance humana). Cada verbete traz mecanismo, estudos com referências, riscos e status na Anvisa. Não vende substâncias nem informa doses de produtos sem registro.", ""]
    L += ["## Guias completos"] + [f"- [{h['title']}]({SITE}{h['url']}): {h['description']}" for h in hubs] + [""]
    for k, (cname, _) in CATS.items():
        items = [p for p in az if p["category"] == k]
        if items:
            L += [f"## {cname}"] + [f"- [{p['title']}]({SITE}{p['url']}): {p['description']}" for p in items] + [""]
    L += ["## Ferramentas"] + [f"- [{t['title']}]({SITE}{t['url']}): {t['description']}" for t in tools] + [""]
    L += ["## Sobre", f"- [Sobre o autor]({SITE}/sobre/)", f"- [Glossário]({SITE}/glossario/)", f"- [Aviso médico]({SITE}/aviso-medico/)"]
    (OUT / "llms.txt").write_text("\n".join(L) + "\n", encoding="utf-8")
    (OUT / f"{INDEXNOW_KEY}.txt").write_text(INDEXNOW_KEY, encoding="utf-8")
    if os.environ.get("CONTEXT") == "production":  # só no deploy da Netlify: avisa Bing/Yandex das URLs
        import urllib.request
        try:
            body = json.dumps({"host": SITE.split("//")[1], "key": INDEXNOW_KEY, "urlList": [SITE + u for u, _ in urls]}).encode()
            r = urllib.request.urlopen(urllib.request.Request("https://api.indexnow.org/indexnow", body, {"Content-Type": "application/json"}), timeout=15)
            print("IndexNow:", r.status)
        except Exception as ex:  # aviso não pode derrubar o deploy
            print("IndexNow falhou:", ex)
    print(f"ok: {len(posts)} verbetes, {len(urls)} URLs no sitemap -> {OUT}")


if __name__ == "__main__":
    build()
