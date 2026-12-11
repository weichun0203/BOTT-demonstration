# -*- coding: utf-8 -*-
"""BOTT 台灣官網 靜態頁產生器。
執行：python _build/build.py   → 產出 site/*.html
修改代理商資訊、表單網址、圖片，只要改下方 SITE / IMG 設定再重跑。"""
import json, os, html, re

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
OUT = os.path.join(ROOT, "site")

# ───────────────── 基本設定（上線前請確認） ─────────────────
SITE = {
    "name": "bott 台灣",
    "dist_zh": "輔康企業有限公司",            # 台灣代理商（請確認）
    "dist_en": "Forkare Co., Ltd.",
    "tel": "02-2269-4666",
    "tel_href": "tel:+886222694666",
    "fax": "02-2269-4668",
    "email": "service@forkare.com",
    "addr": "238 新北市樹林區中正路 349-3 號",
    "map": "https://www.google.com/maps/search/?api=1&query=%E6%96%B0%E5%8C%97%E5%B8%82%E6%A8%B9%E6%9E%97%E5%8D%80%E4%B8%AD%E6%AD%A3%E8%B7%AF349-3%E8%99%9F",
    "form": "https://tziwtt3a66.jodoo.com/f/6b1b5f0e35583b8d1ec19f7a?ext=BOTT%E5%AE%98%E7%B6%B2",
    "domain": "https://www.bott.com.tw",     # 正式網域（請確認），用於 canonical / OG
}

# 預覽用：直接引用 bott 原廠公開圖片。正式上線前請向原廠取得授權圖檔並改為站內路徑。
B = "https://www.bott.de/var/site/storage/images/"
C = "https://www.bott.com/var/site/storage/images/"
IMG = {
    "hero":      B + "4/1/7/4/4714-1-ger-DE/c72aa160edf3-bott-vario3_03.jpg",
    "vario3":    B + "7/5/1/6/6157-1-ger-DE/a72cceb570bc-01_bott_vario3.jpg",
    "drawers":   B + "8/2/6/0/180628-1-ger-DE/9c623c1f2f71-fe_im_Schubladen_B0A3701.jpg",
    "underfloor":B + "2/5/0/2/162052-1-ger-DE/7d008e52c233-Bild2-Renault-Kangoo-mit-Unterflurmodul.jpg",
    "lining":    B + "5/8/9/1/1985-1-ger-DE/a1ebf1e8b44a-laderaumverkleidung-innen-renault.jpg",
    "light":     B + "9/6/6/1/11669-1-ger-DE/d2b0380c92ca-licht-am-fahrzeug-im-dunkeln-bott-vario3.jpg",
    "caroffice": B + "7/1/2/1/271217-1-ger-DE/78864c3388c8-Bild1-bott-vario-CarOffice-Aufbewahrungssystem-im-Fahrerraum-web.jpg",
    "bottbox":   B + "3/0/8/6/6803-1-ger-DE/a3e8996c3a19-fe_im_bottbox_led_b0a8775.jpg",
    "systainer_use": B + "2/6/4/4/4462-1-ger-DE/53ac43d02631-systainer-toolbox-im-einsatz-festool-werkzeug.jpg",
    "perfo":     B + "3/5/3/8/8353-1-ger-DE/2a5b72d767eb-perfo_wand.jpg",
    "botttainer":B + "1/1/5/2/2511-1-ger-DE/b41cf0e12453-news-bottainer-powered-by-stihl-pritsche.jpg",
    "roof":      B + "3/6/7/3/3763-1-ger-DE/91c2085594b3-news-dachtraeger-03.jpg",
    "ultiloader":B + "3/2/7/7/687723-1-ger-DE/35f0a20dbffa-fe_vg_ULTILoader-in-motion-2.jpg",
    "airline":   B + "7/1/9/1/1917-1-ger-DE/28aacb75539e-fe_la_ladungssicherungsschiene.jpg",
    "net":       B + "4/4/9/1/1944-1-ger-DE/a1c5a29bcf20-fe_la_netz.jpg",
    "bar":       B + "0/2/9/1/1920-1-ger-DE/5f568484fc72-fe_la_spannstange_gross_blau.jpg",
    "strap":     B + "3/2/9/1/1923-3-ger-DE/507d108c1d02-fe-zurrgurt-mit-fitting.jpg",
    "fold_sprinter": B + "1/4/8/2/782841-1-ger-DE/981ce33ce738-Mercedes_Sprinter_Detail_Klappregale_03_V01.jpg",
    "fold_transit":  B + "8/2/8/2/782828-1-ger-DE/2c4049efbb69-Ford_Transit_Klappregale_se_03_V01.jpg",
    "fold_parcel":   B + "0/9/7/2/992790-2-ger-DE/68de9b39abc5-bott-vario3-klappregal-paketentnahme-lieferfahrzeug.jpg",
    "fold_strap":    B + "0/3/8/2/992830-1-ger-DE/c6f04688c688-bott-vario3-klappregal-paketsicherung-zurrgurt.jpg",
    "ladder":    B + "9/5/0/2/2059-1-ger-DE/342262f1237f-bott-vario3_leiterhalter.jpg",
    "partner":   B + "5/0/8/1/1805-1-ger-DE/e30a25c7f3e6-kleinkastenwagen_peugeot_partner_bestueckt_offene-hecktueren.jpg",
    "sprinter":  B + "9/8/7/1/1789-1-ger-DE/2985107b5387-grossraumtransporter_mercedes_benz_re_li_festool_bott_spannstange.jpg",
    "fire":      B + "0/7/4/3/893470-3-ger-DE/a6483ab0fb62-MAN-TGE-Feuerwehr-Ausbau-von-bott.png",
    "starterS":  B + "6/0/1/6/766106-3-ger-DE/8de06ee5f865-70099110_StarterPaket_S.jpg",
    "starterM":  B + "0/1/1/6/766110-3-ger-DE/9d3a105f59ce-70099111_StarterPaket_M.jpg",
    "starterL":  B + "4/1/1/6/766114-3-ger-DE/4591055abdcb-70099112_StarterPaket_L.jpg",
    "sysM":      B + "6/9/3/8/8396-3-ger-DE/e3a124641237-Systainer3-M.png",
    "sysL":      B + "3/9/3/8/8393-2-ger-DE/715d61ed1250-Systainer3-L.jpg",
    "sysXXL":    B + "7/1/1/5/275117-20-eng-DE/c27fd5258d03-Koffersystem-Systainer3-XXL.jpg",
    "history":   C + "3/3/6/5/265633-16-eng-DE/161b6183667d-1930_Gruendung-Firma-Bott_sw.jpg",
    "award":     C + "4/6/0/5/15064-2-ger-DE/621ba260a708-2020_bott-vario3-if-design-award-und-reddot.jpg",
    "center":    C + "7/7/6/9/269677-20-eng-DE/d17202e1d98c-bo_we_Kundencenter_Aussen_B0A5192.jpg",
    "sprinter2": C + "2/4/2/4/54242-1-ger-DE/4bee2e4b604b-fe_pb_mb_sprinter06_14.jpg",
}


# ───────────────── 語言設定：中文 site/、英文 site/en/ ─────────────────
L = {"lang": "zh"}
def set_lang(lang):
    L["lang"] = lang
def EN():
    return L["lang"] == "en"

SITE_EN = {
    "dist": "Forkare Co., Ltd.",
    "tel": "+886-2-2269-4666",
    "fax": "+886-2-2269-4668",
    "addr": "No. 349-3, Zhongzheng Rd., Shulin Dist., New Taipei City 238, Taiwan",
}

PRODUCTS_ZH = [
    ("bott-vario3.html", "bott vario3 車廂貨架系統"),
    ("folding-shelves.html", "折疊貨架（快遞物流）"),
    ("starter-packages.html", "Starter 入門套件 S / M / L"),
    ("cases-storage.html", "Systainer³・bottBox・perfo 收納"),
    ("roof-racks.html", "車頂架與 ULTILoader 梯架"),
    ("accessories.html", "繫固・電力照明・車內配件"),
]
PRODUCTS_EN = [
    ("bott-vario3.html", "bott vario3 Van Racking"),
    ("folding-shelves.html", "Folding Shelves (Last Mile)"),
    ("starter-packages.html", "Starter Packages S / M / L"),
    ("cases-storage.html", "Systainer³ · bottBox · perfo"),
    ("roof-racks.html", "Roof Racks & ULTILoader"),
    ("accessories.html", "Load Securing · Power · Interior"),
]
NAV_ZH = [("index.html", "首頁"), ("about.html", "關於 bott"), ("products.html", "產品系統"), ("industries.html", "行業方案"),
          ("vehicles.html", "適用車型"), ("references.html", "應用案例"), ("service.html", "服務與保固"), ("news.html", "知識專欄"), ("contact.html", "聯絡我們")]
NAV_EN = [("index.html", "Home"), ("about.html", "About bott"), ("products.html", "Products"), ("industries.html", "Industries"),
          ("vehicles.html", "Vehicles"), ("references.html", "References"), ("service.html", "Service"), ("news.html", "Insights"), ("contact.html", "Contact")]

T = {  # 版型共用字串
    "zh": dict(home="首頁", overview="產品總覽", cta="免費規劃諮詢", call="來電", menu="開啟選單", submenu="展開產品選單", tagline="德國車廂改裝系統",
               cta_h="您的專屬車廂方案", cta_p="依您的行業與工作流程，量身規劃 bott 車廂改裝，讓每一趟出車都更有效率。", cta_form="填寫需求表單",
               about_f="1930 年創立於德國 Gaildorf 的家族企業。bott vario3 車廂貨架系統，為技術工種、服務車隊與公共服務打造輕量、模組化、經撞擊測試的行動工作空間。",
               f_prod="產品系統", f_exp="探索", f_dist="台灣授權代理", tel="電話", fax="傳真", privacy="隱私權政策", top="回到頁首",
               exp=[("industries.html", "行業方案"), ("vehicles.html", "適用車型"), ("references.html", "應用案例"), ("service.html", "服務流程與保固"), ("news.html", "知識專欄"), ("faq.html", "常見問題")],
               legal="bott 台灣授權代理。bott、bott vario3 為 Bott GmbH &amp; Co. KG 之商標，本網站由台灣授權代理商經營。",
               hero_b1="預約免費規劃", hero_b2="看產品系統", related="相關產品", view="查看產品 →", more="了解更多 →",
               suffix="｜bott 台灣", sw="EN", sw_label="English"),
    "en": dict(home="Home", overview="All products", cta="Free consultation", call="Call", menu="Open menu", submenu="Show product menu", tagline="German van racking systems",
               cta_h="Your vehicle solution", cta_p="We plan a bott van conversion around your trade and workflow, so every trip runs more efficiently.", cta_form="Send an inquiry",
               about_f="A family-owned German company founded in Gaildorf in 1930. The bott vario3 van racking system turns vehicles into lightweight, modular, crash-tested mobile workshops for trades, service fleets and public services.",
               f_prod="Products", f_exp="Explore", f_dist="Authorised distributor in Taiwan", tel="Tel", fax="Fax", privacy="Privacy policy", top="Back to top",
               exp=[("industries.html", "Industries"), ("vehicles.html", "Vehicles"), ("references.html", "References"), ("service.html", "Service & warranty"), ("news.html", "Insights"), ("faq.html", "FAQ")],
               legal="Authorised bott distributor in Taiwan. bott and bott vario3 are trademarks of Bott GmbH &amp; Co. KG. This website is operated by the authorised Taiwanese distributor.",
               hero_b1="Book a free consultation", hero_b2="Explore products", related="Related products", view="View product →", more="Learn more →",
               suffix=" | bott Taiwan", sw="中文", sw_label="繁體中文"),
}
def t(k): return T[L["lang"]][k]
def PRODUCTS(): return PRODUCTS_EN if EN() else PRODUCTS_ZH

e = html.escape
CUR = {"slug": "index.html"}

# ───────────────── 版型元件 ─────────────────
def header(slug):
    items = []
    for href, label in (NAV_EN if EN() else NAV_ZH):
        sub = PRODUCTS() if href == "products.html" else None
        on = ' class="on"' if href == slug or (sub and slug in [s[0] for s in sub]) else ""
        if sub:
            menu = "".join(f'<a href="{h}">{l}</a>' for h, l in sub)
            items.append(f'<div class="dd"><a href="{href}"{on}>{label}</a><button type="button" class="dd-toggle" aria-expanded="false" aria-label="{t("submenu")}">▾</button><div class="menu"><a href="{href}"><b>{t("overview")}</b></a>{menu}</div></div>')
        else:
            items.append(f'<a href="{href}"{on}>{label}</a>')
    other = ("../" if EN() else "en/") + slug
    tel = SITE_EN["tel"] if EN() else SITE["tel"]
    return f'''<header class="site"><div class="wrap">
<a class="brand" href="index.html" aria-label="bott Taiwan"><span class="mark">bott</span><span class="tw"><b>bott Taiwan</b>{t("tagline")}</span></a>
<button type="button" class="burger" aria-label="{t("menu")}" aria-expanded="false" aria-controls="site-nav"><span></span><span></span><span></span></button>
<nav class="main" id="site-nav">{"".join(items)}<div class="nav-m-extra"><a class="lang-m" href="{other}" hreflang="{'zh-Hant' if EN() else 'en'}">{t("sw_label")}</a><a class="tel-m" href="{SITE["tel_href"]}">{t("call")} {tel}</a><a class="btn" href="contact.html#form">{t("cta")}</a></div></nav>
<a class="hdr-tel" href="{SITE["tel_href"]}" aria-label="{t("call")}"><svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.6"><path d="M5 4h4l2 5-2.5 1.5a11 11 0 0 0 5 5L15 13l5 2v4a2 2 0 0 1-2 2A16 16 0 0 1 3 6a2 2 0 0 1 2-2"/></svg>{tel}</a>
<a class="lang" href="{other}" hreflang="{'zh-Hant' if EN() else 'en'}" title="{t("sw_label")}"><svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.6"><circle cx="12" cy="12" r="9"/><path d="M3 12h18M12 3c2.5 2.7 3.8 5.7 3.8 9s-1.3 6.3-3.8 9c-2.5-2.7-3.8-5.7-3.8-9S9.5 5.7 12 3z"/></svg>{t("sw")}</a>
<a class="btn hdr" href="contact.html#form">{t("cta")}</a>
</div></header>'''

def footer():
    prod = "".join(f'<li><a href="{h}">{l}</a></li>' for h, l in PRODUCTS())
    exp = "".join(f'<li><a href="{h}">{l}</a></li>' for h, l in t("exp"))
    if EN():
        dist = f'''<li>{SITE_EN["dist"]}</li><li><a href="{SITE["map"]}" target="_blank" rel="noopener">{SITE_EN["addr"]}</a></li><li>{t("tel")} <a href="{SITE["tel_href"]}">{SITE_EN["tel"]}</a><br>{t("fax")} {SITE_EN["fax"]}</li><li><a href="mailto:{SITE["email"]}">{SITE["email"]}</a></li>'''
        tel = SITE_EN["tel"]; copy = f'© 2026 {SITE["dist_en"]} | {t("legal")}'
    else:
        dist = f'''<li>{SITE["dist_zh"]}</li><li><a href="{SITE["map"]}" target="_blank" rel="noopener">{SITE["addr"]}</a></li><li>電話 <a href="{SITE["tel_href"]}">{SITE["tel"]}</a>　傳真 {SITE["fax"]}</li><li><a href="mailto:{SITE["email"]}">{SITE["email"]}</a></li>'''
        tel = SITE["tel"]; copy = f'© 2026 {SITE["dist_zh"]} {SITE["dist_en"]}｜{t("legal")}'
    return f'''<section class="cta-zone"><span class="dots"></span><div class="wrap"><div class="cta-box"><div><h2>{t("cta_h")}</h2><p>{t("cta_p")}</p></div>
<div class="btns"><a class="btn light" href="contact.html#form">{t("cta_form")}</a><a class="btn ghost-light" href="{SITE["tel_href"]}">{t("call")} {tel}</a></div></div></div></section>
<footer class="site"><div class="wrap"><div class="cols">
<div><a class="brand" href="index.html"><span class="mark">bott</span><span class="tw"><b>bott Taiwan</b>{t("tagline")}</span></a>
<p style="margin-top:16px">{t("about_f")}</p></div>
<div><h4>{t("f_prod")}</h4><ul>{prod}</ul></div>
<div><h4>{t("f_exp")}</h4><ul>{exp}</ul></div>
<div><h4>{t("f_dist")}</h4><ul>{dist}</ul></div>
</div></div>
<div class="legal"><div class="wrap"><span>{copy}</span><span><a href="privacy.html">{t("privacy")}</a>　|　<a href="{("../" if EN() else "en/") + CUR["slug"]}">{t("sw_label")}</a></span></div></div>
</footer>
<a class="to-top" href="#top" aria-label="{t("top")}">↑</a>
<a class="btn float-cta" href="contact.html#form">{t("cta")}</a>'''

def page(slug, title, desc, body, schema=None):
    CUR["slug"] = slug
    path = "" if slug == "index.html" else slug
    url_zh = f'{SITE["domain"]}/{path}'
    url_en = f'{SITE["domain"]}/en/{path}'
    url = url_en if EN() else url_zh
    ld = [{
        "@context": "https://schema.org", "@type": "LocalBusiness",
        "name": (f'{SITE["dist_en"]} (authorised bott distributor in Taiwan)' if EN() else f'{SITE["dist_zh"]}（bott 台灣授權代理）'),
        "telephone": SITE["tel"], "email": SITE["email"],
        "address": ({"@type": "PostalAddress", "streetAddress": "No. 349-3, Zhongzheng Rd.", "addressLocality": "Shulin Dist.", "addressRegion": "New Taipei City", "postalCode": "238", "addressCountry": "TW"} if EN() else
                    {"@type": "PostalAddress", "streetAddress": "中正路 349-3 號", "addressLocality": "樹林區", "addressRegion": "新北市", "postalCode": "238", "addressCountry": "TW"}),
        "url": url,
    }]
    if schema: ld.append(schema)
    ldjs = "".join(f'<script type="application/ld+json">{json.dumps(x, ensure_ascii=False)}</script>' for x in ld)
    full = title if slug == "index.html" else f"{title}{t('suffix')}"
    css = "../assets/site.css" if EN() else "assets/site.css"
    doc = f'''<!DOCTYPE html>
<html lang="{'en' if EN() else 'zh-Hant-TW'}"><head>
<meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1"><meta name="theme-color" content="#13A538">
<title>{e(full)}</title>
<meta name="description" content="{e(desc)}">
<link rel="canonical" href="{url}">
<link rel="alternate" hreflang="zh-Hant-TW" href="{url_zh}"><link rel="alternate" hreflang="en" href="{url_en}"><link rel="alternate" hreflang="x-default" href="{url_zh}">
<meta property="og:type" content="website"><meta property="og:title" content="{e(full)}"><meta property="og:description" content="{e(desc)}"><meta property="og:url" content="{url}"><meta property="og:image" content="{IMG["hero"]}"><meta property="og:locale" content="{'en_US' if EN() else 'zh_TW'}"><meta property="og:locale:alternate" content="{'zh_TW' if EN() else 'en_US'}">
<link rel="preconnect" href="https://fonts.googleapis.com"><link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link href="https://fonts.googleapis.com/css2?family=Barlow:wght@400;500;600;700&family=Hind:wght@300;400;500;600&family=Noto+Sans+TC:wght@400;500;700&display=swap" rel="stylesheet">
<link rel="stylesheet" href="{css}">
{ldjs}
</head><body id="top" class="{'lang-en' if EN() else 'lang-zh'}">
{header(slug)}
<main>
{body}
</main>
{footer()}
<script src="{'../' if EN() else ''}assets/site.js" defer></script>
</body></html>'''
    doc = re.sub(r'(</div>\s*)(<img [^>]*>)', r'\1<div class="media">\2</div>', doc)
    out = os.path.join(OUT, "en") if EN() else OUT
    os.makedirs(out, exist_ok=True)
    with open(os.path.join(out, slug), "w", encoding="utf-8") as f:
        f.write(doc)
    print("wrote", ("en/" if EN() else "") + slug)

def hero(eyebrow, h1, lead, img, btns=True, sub=False, crumbs=None):
    cr = ""
    if crumbs:
        cr = f'<div class="crumbs"><a href="index.html">{t("home")}</a>' + "".join(
            f' / <a href="{h}">{l}</a>' if h else f" / {l}" for h, l in crumbs) + "</div>"
    b = (f'<div class="btns"><a class="btn light" href="contact.html#form">{t("hero_b1")}</a>'
         f'<a class="btn ghost-light" href="products.html">{t("hero_b2")}</a></div>') if btns is True else (btns or "")
    ld = f'<p class="lead">{lead}</p>' if lead else ""
    return f'''<section class="hero{' sub' if sub else ''}"><span class="dots"></span><div class="wrap">
<div class="img" style="background-image:url('{img}')" role="img" aria-label="{e(re.sub('<[^>]+>','',h1))}"></div>
<div class="box"><div>{cr}<span class="eyebrow">{eyebrow}</span><h1>{h1}</h1>{ld}</div>{b}</div></div></section>'''

def hl(txt):
    """仿 bott 標題：開頭加淺綠螢光底線（中文取前幾字、英文取前兩個字）"""
    if "<" in txt: return txt
    if EN():
        w = txt.split(" ")
        n = 2 if len(w) > 3 else 1
        return f'<span class="hl">{" ".join(w[:n])}</span> ' + " ".join(w[n:])
    n = 4 if len(txt) > 8 else 2
    return f'<span class="hl">{txt[:n]}</span>{txt[n:]}'

def head(eyebrow, h2, lead="", center=False):
    return f'<div class="head{" center" if center else ""}"><span class="eyebrow">{eyebrow}</span><h2>{hl(h2)}</h2>{f"<p class=lead>{lead}</p>" if lead else ""}</div>'

def card(href, img, title, text, tags=(), more=None):
    more = more or t("more")
    tg = "".join(f'<span class="tag">{x}</span>' for x in tags)
    im = f'<img src="{img}" alt="{e(title)}" loading="lazy">' if img else ""
    tag = "a" if href else "div"
    hr = f' href="{href}"' if href else ""
    mo = f'<span class="more">{more}</span>' if href else ""
    return f'<{tag} class="card"{hr}>{im}<div class="body">{tg}<h3>{title}</h3><p>{text}</p>{mo}</div></{tag}>'

def feature(ic, title, text):
    return f'<div class="feature"><div class="ic">{ic}</div><h3>{title}</h3><p>{text}</p></div>'

def spec(rows, headrow=None):
    th = ""
    if headrow:
        th = "<thead><tr>" + "".join(f"<th>{c}</th>" for c in headrow) + "</tr></thead>"
        body = "".join("<tr>" + "".join(f"<td>{c}</td>" for c in r) + "</tr>" for r in rows)
    else:
        body = "".join(f"<tr><th>{k}</th><td>{v}</td></tr>" for k, v in rows)
    return f'<div class="table-wrap"><table class="spec">{th}<tbody>{body}</tbody></table></div>'

def faq(items):
    h = '<div class="faq">' + "".join(f"<details><summary>{q}</summary><div>{a}</div></details>" for q, a in items) + "</div>"
    schema = {"@context": "https://schema.org", "@type": "FAQPage", "mainEntity": [
        {"@type": "Question", "name": q, "acceptedAnswer": {"@type": "Answer", "text": re.sub('<[^>]+>', '', a)}} for q, a in items]}
    return h, schema

def checks(items):
    return '<ul class="check">' + "".join(f"<li>{x}</li>" for x in items) + "</ul>"

def section(inner, cls=""):
    return f'<section class="block {cls}"><div class="wrap">{inner}</div></section>'

STEPS_ZH = [
    ("線上需求表單", "填寫車型、行業與收納需求，3 分鐘完成。"),
    ("需求訪談", "顧問了解工具、耗材、取用動線與載重。"),
    ("實車丈量", "到府或到廠量測貨廂尺寸、輪拱與門框。"),
    ("原廠配置規劃", "以 bott 原廠配置工具規劃，提供配置圖與逐項報價。"),
    ("原廠進口・專業安裝", "德國原廠模組進口，由受訓技師施工。"),
    ("交車教學・售後", "操作與繫固教學，在地保固與維修。"),
]
STEPS_EN = [
    ("Online inquiry", "Tell us your vehicle, trade and storage needs in about 3 minutes."),
    ("Needs analysis", "Our consultant reviews your tools, consumables, workflow and payload."),
    ("Vehicle survey", "We measure the cargo area, wheel arches and door openings on site."),
    ("bott planning", "Planned with bott's own configuration tools, with a layout drawing and itemised quote."),
    ("Import & installation", "Original modules imported from Europe and fitted by trained technicians."),
    ("Handover & after-sales", "Operation and load-securing briefing, plus local warranty and repairs."),
]
def steps():
    return '<div class="steps">' + "".join(f'<div class="step"><h4>{a}</h4><p>{b}</p></div>' for a, b in (STEPS_EN if EN() else STEPS_ZH)) + "</div>"

def related(exclude):
    cards = [(h, l) for h, l in PRODUCTS() if h != exclude][:3]
    imgs = {"bott-vario3.html": IMG["vario3"], "folding-shelves.html": IMG["fold_parcel"], "starter-packages.html": IMG["starterM"],
            "cases-storage.html": IMG["systainer_use"], "roof-racks.html": IMG["ultiloader"], "accessories.html": IMG["airline"]}
    return section(head("RELATED", t("related")) + '<div class="grid g3">' + "".join(
        card(h, imgs[h], l, "", more=t("view")) for h, l in cards) + "</div>", "alt")

os.makedirs(OUT, exist_ok=True)
