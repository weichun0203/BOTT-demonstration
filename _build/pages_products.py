# -*- coding: utf-8 -*-
from build import *
set_lang("zh")

def cta_line(txt):
    return f'<div class="btns"><a class="btn" href="contact.html#form">{txt}</a><a class="btn ghost" href="vehicles.html">確認適用車型</a></div>'

P = "products.html"

# ───────────── bott vario3 ─────────────
body = hero("VAN RACKING SYSTEM", "bott vario3<br>模組化車廂貨架系統", "第三代 bott vario 系統，2019 年上市、2020 年獲 iF Design Award。抽屜、層架、地板下模組、內襯、照明與繫固——依您的工作重新組合車廂。", IMG["vario3"], sub=True, crumbs=[(P, "產品系統"), (None, "bott vario3")])
body += '<nav class="anchor-nav"><div class="wrap"><a href="#modules">模組組成</a><a href="#safety">安全驗證</a><a href="#spec">規格</a><a href="#fleet">車隊方案</a><a href="#faq">常見問題</a></div></nav>'
body += section(f'''<div class="split"><div>{head("OVERVIEW", "為專業工作者設計的行動工作站")}
<p>bott vario3 是 bott 的高階模組化車廂貨架系列，適用於技術工種、維修服務與營建業。每一個模組都能依工具尺寸、取用頻率與載重分配位置，讓常用工具伸手可及、重物放在低處、車廂動線不再卡卡。</p>
{checks(["鋁合金與鋼材複合結構，兼顧剛性與輕量", "模組化設計：可依需求增減，日後擴充不必整組重做", "螺栓鎖固結構，滿載撞擊測試中抽屜保持關閉", "可整合照明、電源與數位化車隊管理"])}{cta_line("規劃我的 vario3 車廂")}</div>
<img src="{IMG["hero"]}" alt="bott vario3 車廂貨架" loading="lazy"></div>''')
mods = [
    ("drawers", "全伸出抽屜與隔板", "抽屜完全拉出，單格最高承重 70 kg；可搭配隔板與小零件盒。另有旋轉抽屜，從車外即可取用。"),
    ("underfloor", "地板下模組與載貨地板", "利用車廂地板下方空間收納長料與重物，伸縮滑軌承重最高 200 kg。"),
    ("lining", "貨廂內襯", "依車型客製側板與地板內襯，保護車體、方便清潔，維持車輛價值。"),
    ("light", "照明與電力", "車內外 LED 照明、獨立電源、整合式逆變器，可搭配警示燈與通訊設備。"),
    ("caroffice", "bott vario CarOffice", "掛在副駕座椅上的行動辦公收納，文件、平板、筆電各有位置。"),
    ("bottbox", "bottBox 與 TiltBox", "附可視窗的小零件盒，螺絲、接頭、端子分類存放，一眼找到。"),
]
body += section(head("MODULES", "模組組成", "以下模組可自由組合，由顧問依車型與行業建議配置。") + '<div class="grid g3" id="modules">' +
    "".join(card(None, IMG[k], t, d) for k, t, d in mods) + "</div>", "alt")
body += f'''<section class="block dark" id="safety"><div class="wrap"><div class="split">
<div><span class="eyebrow">SAFETY</span><h2>滿載撞擊測試，安全不是口號</h2>
<p class="lead">急煞或碰撞時，後廂的工具與零件會以數倍重量往前衝。bott vario3 由獨立專家於<b>滿載車輛</b>上進行 <b>50 km/h 撞擊測試</b>（原廠公布依 ECE R44 測試程序），模擬嚴重交通事故，驗證抽屜保持關閉、貨物不飛出。</p>
<p class="muted">產品依 DIN EN ISO 9001 品質管理與 ISO 14001 環境管理生產。實際測試條件以 bott 原廠技術文件為準。</p>
<div class="btns"><a class="btn" href="article-crash-safety.html">閱讀：為什麼要做撞擊測試</a></div></div>
<img src="{IMG["award"]}" alt="bott vario3 設計獎" loading="lazy"></div></div></section>'''
body += section(head("SPECIFICATIONS", "規格一覽", "公開數字，讓採購決策有依據。") + '<div id="spec"></div>' + spec([
    ("系統定位", "高階模組化車廂貨架（premium modular series）"),
    ("主要材質", "鋁合金型材與鋼材複合結構"),
    ("抽屜", "全伸出，單格最高承重 70 kg；可選隔板、小零件盒、旋轉抽屜"),
    ("地板下模組", "伸縮滑軌承重最高 200 kg"),
    ("安全驗證", "滿載 50 km/h 撞擊測試（依原廠公布測試程序）"),
    ("品質管理", "DIN EN ISO 9001 / ISO 14001"),
    ("設計獎項", "iF Design Award 2020"),
    ("適用車型", "小型、中型、大型廂型車，皮卡可搭配 bottTainer；以實車丈量確認"),
    ("繫固系統", "Airline 導軌、C-Lash 專利系統、載貨網、綁帶"),
    ("規劃方式", "bott 原廠配置工具規劃，提供配置圖與逐項報價"),
]) + '<p class="note">規格資料整理自 bott 原廠公開資料（bott.de，2026 年 12 月）。實際配置與承重依車型、模組組合而定，以正式報價文件為準。</p>')
body += section(f'''<div class="split rev" id="fleet"><div>{head("FLEET", "5 台到 500 台的車隊方案")}
<p>擁有多台工作車的企業，最怕每台車配置不同、管理困難。bott 車隊方案提供：</p>
{checks(["標準化配置：同一行業同一套配置，人員換車也找得到工具", "跨車型相容：不同品牌、不同車長維持一致的收納邏輯", "集中專案管理：從規劃、排程到分批交車由專人統籌", "可整合數位車輛資料、智慧存放與充電管理"])}
<div class="btns"><a class="btn" href="contact.html#form">洽詢車隊方案</a></div></div>
<img src="{IMG["sprinter2"]}" alt="Mercedes-Benz Sprinter bott 車隊改裝" loading="lazy"></div>''', "alt")
fh, fs = faq([
    ("bott vario3 可以裝在我的車上嗎？", "bott 原廠對多數歐系、日系、韓系廂型車提供方案，請先參考「適用車型」頁，或填寫表單由顧問安排實車丈量確認。"),
    ("裝了貨架會不會很重、很耗油？", "vario3 採鋁合金與鋼材複合模組，並可依實際需求精簡模組數量。顧問會在規劃時一併評估總重量與配重位置。"),
    ("之後工作內容改變，可以調整嗎？", "可以。vario3 為模組化系統，可加裝、移位或更換模組，不需整組重做。"),
    ("換車時貨架可以移到新車嗎？", "視新舊車型與模組而定，可由台灣代理技師評估拆裝移轉的可行性。"),
])
body += section(head("FAQ", "常見問題") + f'<div id="faq">{fh}</div>')
body += related("bott-vario3.html")
page("bott-vario3.html", "bott vario3 車廂貨架系統｜抽屜 70 kg・滿載撞擊測試", "bott vario3 模組化車廂貨架：全伸出抽屜單格 70 kg、地板下模組 200 kg、滿載 50 km/h 撞擊測試、iF 設計獎。台灣授權代理提供規劃與安裝。", body, fs)

# ───────────── 折疊貨架 ─────────────
body = hero("FOLDING SHELVES", "折疊貨架<br>空車放大件，滿載分層放", "為快遞、物流與配送車設計。氣壓彈簧與阻尼型材輔助，單手即可收折，一台車同時應付大型貨件與小包裹。", IMG["fold_parcel"], sub=True, crumbs=[(P, "產品系統"), (None, "折疊貨架")])
body += section(f'''<div class="split"><div>{head("LAST MILE", "最後一哩配送的空間解法")}
<p>配送車每天面對的貨量與尺寸都不同：早上一車小包裹、下午一件大家電。固定式層架佔空間，沒有層架又一團亂。bott vario3 折疊貨架讓兩種需求在同一台車上切換。</p>
{checks(["氣壓彈簧與阻尼型材：收折輕鬆、不會猛然彈落", "三種深度可選，最多可疊三層", "可整合 LED 燈條，夜間與地下室取件清楚", "與 C-Lash / Front-Lash 繫固系統相容", "層板防滑墊，行車時包裹不滑動"])}{cta_line("詢問折疊貨架")}</div>
<img src="{IMG["fold_sprinter"]}" alt="Mercedes-Benz Sprinter 折疊貨架與照明" loading="lazy"></div>''')
body += section(head("USE CASES", "適用情境") + '<div class="grid g4">' +
    feature("04", "快遞包裹（CEP）", "包裹依路線分層擺放，到點即取。") +
    feature("02", "花藝與生鮮配送", "易損商品分層放置，避免擠壓。") +
    feature("03", "零件貿易・補貨", "零件與自動販賣機補貨，分類清楚。") +
    feature("04", "宅配・家電配送", "收起層架即可載運大型貨件。") + "</div>", "alt")
body += section('<div class="grid g2">' + card(None, IMG["fold_transit"], "Ford Transit 折疊貨架 × 張力桿", "折疊貨架搭配張力桿固定貨物，兼顧彈性與安全。") +
    card(None, IMG["fold_strap"], "綁帶固定包裹", "層架上的包裹可再以綁帶固定，急煞時不散落。") + "</div>" +
    '<p class="note">原廠提供 2026 年版折疊貨架型錄，詳細尺寸與承重請向台灣代理索取。</p>')
body += related("folding-shelves.html")
page("folding-shelves.html", "bott 折疊貨架｜快遞物流車 一車兩用", "bott vario3 折疊貨架：氣壓彈簧單手收折、三種深度、可疊三層、LED 燈條與繫固系統相容。適合快遞、物流、配送與補貨車。", body)

# ───────────── Starter ─────────────
body = hero("STARTER PACKAGES", "Starter 入門套件<br>S / M / L", "不想從零開始規劃？bott 原廠預先配好的標準套件，依車長選擇，讓您以最短時間導入德國車廂系統。", IMG["starterM"], sub=True, crumbs=[(P, "產品系統"), (None, "Starter 套件")])
body += section(head("CHOOSE YOUR SIZE", "三種尺寸，對應不同車長", "實際適用車型與內容以原廠套件清單與實車丈量為準。", True) + '<div class="grid g3">' +
    card(None, IMG["starterS"], "Starter S", "適合小型廂型車。左右兩側配置層架與收納，滿足日常工具與耗材需求。", ["小型廂型車"]) +
    card(None, IMG["starterM"], "Starter M", "適合中型廂型車。增加抽屜與收納模組，工具分類更細。", ["中型廂型車"]) +
    card(None, IMG["starterL"], "Starter L", "適合大型廂型車。完整配置，含 Workshop MW 1000 等工作站模組。", ["大型廂型車"]) + "</div>")
body += section(f'''<div class="split"><div>{head("WHY STARTER", "為什麼選 Starter 套件？")}
{checks(["配置已由原廠驗證，選擇簡單", "標準化內容，報價與交期更容易掌握", "適合車隊大量導入、維持一致配置", "之後仍可加購 vario3 模組擴充"])}
{cta_line("索取 Starter 套件報價")}</div>
<img src="{IMG["starterL"]}" alt="bott Starter L 套件" loading="lazy"></div>''', "alt")
body += related("starter-packages.html")
page("starter-packages.html", "bott Starter 入門套件 S/M/L｜標準化車廂貨架", "bott Starter 入門套件 S、M、L，依車長預配的標準化車廂貨架，選擇簡單、報價快速，適合車隊導入。", body)

# ───────────── 收納 ─────────────
body = hero("CASES & ORGANISATION", "Systainer³・bottBox・perfo<br>工具從車上到工地一路帶著走", "可堆疊、可上鎖到車架上的收納系統。工具不再散落，下車直接提到工作現場。", IMG["systainer_use"], sub=True, crumbs=[(P, "產品系統"), (None, "收納系統")])
body += '<nav class="anchor-nav"><div class="wrap"><a href="#systainer">Systainer³</a><a href="#bottbox">bottBox</a><a href="#perfo">perfo 穿孔板</a></div></nav>'
body += section(head("SYSTAINER³", "Systainer³ 可堆疊工具箱", "德國製造，與舊款 T-LOC 相容；單箱承重 20 kg，連接後 40 kg。") + '<div id="systainer"></div>' +
    '<div class="grid g3">' + card(None, IMG["sysM"], "Systainer³ M", "396 × 296 mm，高度 112 / 137 / 187 / 237 / 337 / 437 mm。") +
    card(None, IMG["sysL"], "Systainer³ L", "508 × 296 mm，高度 137 / 187 / 237 mm。") +
    card(None, IMG["sysXXL"], "Systainer³ XXL", "792 × 296 mm，高度 237 / 337 mm，適合長型工具。") + "</div>" +
    '<div style="margin-top:24px">' + spec([
        ["Systainer³ M", "396 × 296", "112 / 137 / 187 / 237 / 337 / 437", "20 kg（連接 40 kg）"],
        ["Systainer³ L", "508 × 296", "137 / 187 / 237", "20 kg（連接 40 kg）"],
        ["Systainer³ XXL", "792 × 296", "237 / 337", "20 kg（連接 40 kg）"],
        ["Organizer M89 / L89", "M / L 尺寸", "89（透明蓋）", "—"],
        ["ToolBox L137 / L187 / L237", "L 尺寸", "137 / 187 / 237", "20 kg（連接 40 kg）"],
    ], ["型號", "長 × 寬 (mm)", "高度 (mm)", "承重"]) + "</div>")
body += section(f'''<div class="split" id="bottbox"><div>{head("BOTTBOX", "bottBox 零件盒")}
<p>附可視窗的小零件盒，螺絲、接頭、端子分類存放，不用打開就知道裡面是什麼。bottBox 曾獲 iF Design Award 與 Red Dot Award 設計獎，原廠並提供標籤範本，方便貼標管理。</p>
{checks(["可視窗設計，內容一目了然", "可整合 LED 照明與 TiltBox 傾斜盒", "搭配 vario3 抽屜與層架使用"])}</div>
<img src="{IMG["bottbox"]}" alt="bottBox 零件盒與 LED 照明" loading="lazy"></div>''', "alt")
body += section(f'''<div class="split rev" id="perfo"><div>{head("PERFO", "perfo 穿孔掛板")}
<p>超過 50 年歷史的 bott perfo 鋼製穿孔板，採 38.1 mm（1.5 吋）標準格距，舊款掛件仍可相容使用。最新的 perfo clip 採 100% 再生材料製成。</p>
{checks(["標準格距，掛勾、托架自由排列", "車內側壁、車門內側皆可運用", "與工坊、倉庫的 perfo 系統共用配件"])}
{cta_line("詢問收納方案")}</div>
<img src="{IMG["perfo"]}" alt="perfo 穿孔掛板" loading="lazy"></div>''')
body += related("cases-storage.html")
page("cases-storage.html", "Systainer³ 工具箱・bottBox・perfo 穿孔板｜bott 收納系統", "bott 收納系統：Systainer³ M/L/XXL 可堆疊工具箱（單箱 20 kg）、bottBox 零件盒（iF / Red Dot）、perfo 38.1 mm 穿孔掛板。", body)

# ───────────── 車頂架 ─────────────
body = hero("ROOF RACKS & LADDER SYSTEMS", "車頂架與 ULTILoader 梯架<br>長料、梯子不再爬上爬下", "陽極處理鋁合金車頂架，搭配 bott 集團旗下 Van Guard 的 ULTILoader 梯架，梯子降至腰部高度輕鬆取放。", IMG["ultiloader"], sub=True, crumbs=[(P, "產品系統"), (None, "車頂架與梯架")])
body += section(f'''<div class="split"><div>{head("ROOF RACK", "鋁合金車頂架")}
<p>bott 車頂架採陽極處理鋁合金型材，輕量卻非常堅固，並以空氣力學外型降低風阻與噪音。適合運載管材、長料、梯子等。</p>
{checks(["陽極處理鋁合金，耐候不易鏽蝕", "空氣力學外型，降低風切聲", "可搭配擋貨器、滾輪與梯架"])}</div>
<img src="{IMG["roof"]}" alt="bott 鋁合金車頂架" loading="lazy"></div>''')
body += section(f'''<div class="split rev"><div>{head("ULTILOADER", "ULTILoader 人體工學梯架")}
<p>2025 年 bott 併購英國 Van Guard Accessories，將 ULTILoader 梯架納入產品線。梯子可從車頂側邊降至腰部高度，一人即可安全取放，減少攀爬受傷風險。</p>
{checks(["一人操作，降低高處作業風險", "適合水電、電信、空調、裝修等經常用梯的行業", "原廠另提供 bott × Van Guard 型錄"])}
{cta_line("詢問車頂架與梯架")}</div>
<img src="{IMG["ultiloader"]}" alt="ULTILoader 梯架" loading="lazy"></div>''', "alt")
body += section('<div class="grid g2">' + card(None, IMG["ladder"], "車內梯架", "短梯與摺梯也可固定在車廂內側。") + card(None, IMG["partner"], "小型車也適用", "依車型提供對應方案，以實車丈量確認。") + "</div>")
body += related("roof-racks.html")
page("roof-racks.html", "車頂架與 ULTILoader 梯架｜bott 台灣", "bott 陽極處理鋁合金車頂架與 Van Guard ULTILoader 人體工學梯架，梯子降至腰部高度，一人即可安全取放。", body)

# ───────────── 配件 ─────────────
body = hero("ACCESSORIES", "繫固・電力照明・車內配件", "讓 bott vario3 更完整的關鍵配件：把貨物固定好、把燈打亮、把電接好。", IMG["airline"], sub=True, crumbs=[(P, "產品系統"), (None, "配件")])
body += '<nav class="anchor-nav"><div class="wrap"><a href="#load">貨物繫固</a><a href="#power">電力照明</a><a href="#interior">車內配件</a><a href="#pickup">皮卡 bottTainer</a></div></nav>'
body += section(head("LOAD SECURING", "貨物繫固", "車上載的不只工具，還有設備、瓦斯瓶與長料。固定好，才是真正的安全。") + '<div id="load"></div><div class="grid g4">' +
    card(None, IMG["airline"], "Airline 繫固導軌", "車廂側壁與地板的標準導軌，綁帶與配件可任意定位。") +
    card(None, IMG["net"], "載貨網", "大件或不規則物品以網固定，快速又穩固。") +
    card(None, IMG["bar"], "張力桿", "橫跨車廂撐住貨物，適合箱貨與設備。") +
    card(None, IMG["strap"], "綁帶與配件", "搭配 C-Lash 專利系統與 Front-Lash，另有瓦斯瓶固定架。") + "</div>")
body += section(f'''<div class="split" id="power"><div>{head("POWER & LIGHT", "電力與照明")}
{checks(["車內外 LED 工作燈、貨廂照明", "警示燈與特種信號設備", "整合式逆變器、車載配電箱與獨立電源", "可整合行動網路與通訊設備"])}
<p class="muted small">電力設備安裝涉及車輛電系，將由技師依車型評估並施工。</p></div>
<img src="{IMG["light"]}" alt="bott 車輛照明" loading="lazy"></div>''', "alt")
body += section('<div id="interior"></div>' + head("INTERIOR", "車內配件") + '<div class="grid g3">' +
    card(None, IMG["caroffice"], "bott vario CarOffice", "掛在副駕座椅上的行動辦公收納。") +
    card(None, IMG["lining"], "側板・頂板・地板內襯", "保護車體，維持車輛價值，清潔容易。") +
    card(None, IMG["drawers"], "伸縮桌・長料槽・量尺格", "折疊工作台（可裝虎鉗）、長料槽、量尺收納等小模組。") + "</div>")
body += section(f'''<div class="split rev" id="pickup"><div>{head("PICK-UP", "bottTainer 皮卡後斗工具箱")}
<p>台灣皮卡越來越多，但後斗開放、怕雨又怕被偷。bottTainer 是安裝於皮卡後斗的防盜防雨工具箱，內部可配置抽屜、捲簾或門，讓皮卡也能變身行動工作站。</p>
{cta_line("詢問 bottTainer")}</div>
<img src="{IMG["botttainer"]}" alt="bottTainer 皮卡後斗工具箱" loading="lazy"></div>''')
body += related("accessories.html")
page("accessories.html", "繫固・電力照明・車內配件・bottTainer｜bott 台灣", "bott 配件：Airline 繫固導軌、C-Lash、載貨網、張力桿、LED 照明、逆變器、CarOffice、內襯，以及皮卡後斗 bottTainer 工具箱。", body)
