# -*- coding: utf-8 -*-
from build import *
set_lang("zh")

def ind_block(id_, eyebrow, title, lead, items, img, rec, cls=""):
    rev = " rev" if cls == "alt" else ""
    return f'''<section class="block {cls}" id="{id_}"><div class="wrap"><div class="split{rev}"><div>
<span class="eyebrow">{eyebrow}</span><h2>{title}</h2><p class="lead">{lead}</p>
<div class="pill-row" style="margin-bottom:18px">{"".join(f'<span class="pill">{x}</span>' for x in items)}</div>
<p><b>建議配置：</b>{rec}</p>
<div class="btns"><a class="btn" href="contact.html#form">取得行業配置建議</a></div></div>
<img src="{img}" alt="{e(title)}" loading="lazy"></div></div></section>'''

# ───────────── 行業方案 ─────────────
body = hero("INDUSTRIES", "依行業規劃的車廂方案", "電工要的是線材與端子分類，冷凍空調要的是冷媒鋼瓶固定，快遞要的是彈性空間。bott 依行業提供經驗證的配置。", IMG["sprinter"], sub=True, crumbs=[(None, "行業方案")])
body += '<nav class="anchor-nav"><div class="wrap"><a href="#trade">水電・空調・裝修</a><a href="#service">設備維修・技術服務</a><a href="#public">公共服務・救援</a><a href="#lastmile">快遞・物流</a></div></nav>'
body += ind_block("trade", "TRADE", "水電・空調・裝修師傅", "工具多、耗材雜、常跑工地。把每樣東西放在固定位置，到現場不必翻箱倒櫃。",
    ["電工", "冷凍空調", "衛浴・給排水", "木作・室內裝修", "油漆", "園藝景觀"], IMG["systainer_use"],
    "vario3 抽屜＋bottBox 零件盒＋Systainer³ 工具箱＋車頂架／ULTILoader 梯架＋瓦斯瓶固定架。")
body += ind_block("service", "SERVICE & MAINTENANCE", "設備維修・技術服務", "客服技師一天跑多個案場，零件備品要齊、儀器要保護、報修單要好寫。",
    ["技術客服", "電梯・機電", "機械與工業維修", "堆高機・工程機械", "電動車與充電樁", "醫療與實驗室設備", "工具租賃"], IMG["drawers"],
    "vario3 抽屜與隔板＋地板下模組（200 kg 滑軌）＋CarOffice 行動辦公＋車載電源與逆變器。", "alt")
body += ind_block("public", "PUBLIC SERVICE", "公共服務・救援單位", "緊急任務分秒必爭，裝備必須固定牢靠、取用直覺，並能承受日常高強度使用。",
    ["消防", "救護・指揮車", "警政", "自來水・電力・瓦斯", "林務・市政"], IMG["fire"],
    "客製化貨廂內裝＋Airline 繫固導軌＋警示燈與特種信號＋車載電力；原廠有 MAN TGE 消防車等改裝經驗。")
body += ind_block("lastmile", "LAST MILE", "快遞・物流・配送", "包裹量每天不同，大件小件混載。空間要能變，還要好拿好找。",
    ["快遞包裹", "宅配・家電", "零件配送", "生鮮・花藝", "自動販賣機補貨"], IMG["fold_parcel"],
    "折疊貨架（三種深度、最多三層）＋LED 燈條＋C-Lash / Front-Lash 繫固＋張力桿。", "alt")
page("industries.html", "行業方案｜水電空調・維修服務・公共服務・物流 車廂改裝", "bott 依行業提供車廂改裝方案：水電空調裝修、設備維修技術服務、消防救護公用事業、快遞物流配送，提供建議配置與免費規劃。", body)

# ───────────── 適用車型 ─────────────
rows = [
    ["小型廂型車", "Citroën、Dacia、Fiat、Ford、Mercedes-Benz、Opel、Peugeot、Renault、Volkswagen", "Ford Tourneo Connect、VW Caddy、Peugeot Partner、Citroën Berlingo、Renault Kangoo 等"],
    ["中型廂型車", "Citroën、Fiat、Ford、Hyundai、Mercedes-Benz、Nissan、Opel、Peugeot、Renault、Toyota、Volkswagen", "Ford Transit Custom / Tourneo Custom、Mercedes-Benz Vito、VW Transporter、Toyota Hiace、Hyundai Staria、Kia PV5 等"],
    ["大型廂型車", "Citroën、Fiat、Ford、IVECO、MAN、Mercedes-Benz、Opel、Peugeot、Renault、Volkswagen", "Ford Transit、Mercedes-Benz Sprinter、VW Crafter、MAN TGE、IVECO Daily、Renault Master 等"],
    ["皮卡・平台車", "依車型提供 bottTainer 等方案", "Toyota Hilux、Ford Ranger、Mitsubishi Triton（L200）等"],
]
body = hero("VEHICLES", "適用車型", "bott 原廠針對主要商用車品牌提供車型專屬方案。以下為原廠支援品牌與台灣常見車款，實際相容性以實車丈量確認。", IMG["partner"], sub=True, crumbs=[(None, "適用車型")])
body += section(head("COMPATIBILITY", "車型對照表", "找不到您的車？沒關係，填寫表單告訴我們車廠、車型與車長，顧問會為您確認。") +
    spec(rows, ["車型類別", "bott 原廠支援品牌", "台灣常見車款（需實車確認）"]) +
    '<p class="note">原廠支援品牌整理自 bott 原廠公開資料；台灣常見車款為代理商評估清單，因台灣車型年份、軸距與車頂高度可能與歐洲規格不同，正式配置以實車丈量與原廠資料為準。</p>')
body += section(head("BRAND-SPECIFIC", "車型專屬方案的好處") + '<div class="grid g3">' +
    feature("01", "貼合車體線條", "依車型的輪拱、側窗與門框設計，空間不浪費。") +
    feature("02", "利用原車固定點", "盡量利用原車結構固定，降低對車體的破壞。") +
    feature("03", "內襯一起規劃", "側板、地板內襯依車型裁切，保護車輛價值。") + "</div>", "alt")
body += section(f'<div style="text-align:center">{head("CHECK YOUR VAN", "告訴我們您的車", "請準備：車廠、車型、年份、車長／軸距、車頂高度。", True)}<div class="btns" style="justify-content:center"><a class="btn" href="contact.html#form">填寫車型與需求</a></div></div>')
page("vehicles.html", "適用車型｜Transit、Sprinter、Crafter、Hiace 等商用車 bott 改裝", "bott 車廂貨架適用車型：Ford、Mercedes-Benz、Volkswagen、Toyota、Hyundai、Kia、Renault、Peugeot、MAN、IVECO 等小型、中型、大型廂型車與皮卡。", body)

# ───────────── 應用案例 ─────────────
refs = [
    ("fire", "消防・MAN TGE", "消防車貨廂改裝", "以 MAN TGE 為基礎的消防車內裝，救援裝備分區固定、快速取用。"),
    ("fold_sprinter", "物流・Mercedes-Benz Sprinter", "配送車折疊貨架", "折疊貨架結合 LED 照明，包裹分層存放，空車時可收起載運大件。"),
    ("underfloor", "服務・Renault Kangoo", "小型車地板下模組", "小型廂型車利用地板下空間收納長料與重物，車廂保持平整。"),
    ("sprinter", "技術工種・Mercedes-Benz", "大型廂型車工具車", "抽屜、層架、Systainer³ 與張力桿組合的完整行動工坊。"),
    ("botttainer", "園藝景觀・皮卡", "bottTainer 皮卡後斗", "後斗防盜防雨工具箱，搭配電動工具收納。"),
    ("partner", "服務・Peugeot Partner", "小型廂型車全配置", "小車也能有條理：層架、零件盒與繫固一次到位。"),
]
body = hero("REFERENCES", "應用案例", "bott 在歐洲服務能源、公用事業、技術服務、救援單位與無數專業師傅。以下為原廠國際案例，台灣實車案例陸續更新中。", IMG["fire"], sub=True, crumbs=[(None, "應用案例")])
body += section(head("INTERNATIONAL", "bott 原廠國際案例") + '<div class="grid g3">' +
    "".join(card(None, IMG[k], t, d, [tag]) for k, tag, t, d in refs) + "</div>" +
    '<p class="note">案例圖片與內容來源：bott 原廠公開資料。原廠合作客戶涵蓋能源、化工、電動工具、車隊服務等領域。</p>')
body += section(f'''<div class="split"><div>{head("TAIWAN", "台灣首批實車案例募集中")}
<p>bott 正式進入台灣，我們正在尋找首批合作車主與企業車隊。首批客戶可享專人全程規劃，完工後經您同意，將以實車案例分享於本站。</p>
{checks(["專人需求訪談與實車丈量", "原廠配置圖與逐項報價", "完工拍攝紀錄（經同意後刊登）"])}
<div class="btns"><a class="btn" href="contact.html#form">報名首批實車規劃</a></div></div>
<img src="{IMG["drawers"]}" alt="bott 車廂改裝抽屜" loading="lazy"></div>''', "alt")
page("references.html", "應用案例｜bott 車廂改裝國際案例與台灣實車", "bott 車廂改裝應用案例：消防車、配送車折疊貨架、小型車地板下模組、技術工種工具車、皮卡 bottTainer。台灣首批實車規劃募集中。", body)

# ───────────── 服務與保固 ─────────────
body = hero("SERVICE", "服務流程與保固", "從第一通電話到交車後的每一次保養，都有固定窗口。流程清楚，費用透明。", IMG["center"], sub=True, crumbs=[(None, "服務與保固")])
body += section(head("PROCESS", "六步驟服務流程", "", True) + steps())
body += section(head("WHAT YOU GET", "每一位客戶都會拿到") + '<div class="grid g3">' +
    feature("01", "配置圖", "以 bott 原廠配置工具規劃，安裝前就看得到成品樣貌。") +
    feature("02", "逐項報價單", "每一個模組、配件與工資分項列出，不用猜。") +
    feature("03", "交車與保固文件", "操作說明、繫固教學與保固資料一併交付。") + "</div>", "alt")
body += section(f'''<div class="split"><div>{head("WARRANTY", "保固與售後")}
<p><b>原廠產品保固：</b>依 bott 原廠「採購、組裝與保固條款」（Purchasing, Assembly and Warranty Conditions）提供。</p>
<p><b>台灣安裝施工保固：</b>由台灣授權代理提供，保固期間與範圍載明於正式報價單與保固書。</p>
{checks(["固定售後窗口，電話、Email、線上表單皆可報修", "原廠零件由台灣代理統一訂購", "保固期後仍提供維修、調整與模組擴充服務", "換車時可評估拆裝移轉"])}
<p class="muted small">保固排除事項通常包含：事故、天災、超載、非授權拆改等，詳細內容以保固書為準。</p></div>
<img src="{IMG["sprinter2"]}" alt="bott 售後服務" loading="lazy"></div>''')
fh, fs = faq([
    ("規劃與丈量需要付費嗎？", "需求訪談與初步規劃不收費；實車丈量安排方式與地點，顧問會在聯繫時與您確認。"),
    ("從下訂到交車大約多久？", "bott 模組由德國原廠進口，交期依配置內容與原廠庫存而定，報價時會提供預估交期；車隊可分批交車。"),
    ("報修要準備什麼？", "請提供車牌號碼、問題照片或影片與簡短描述，透過電話、Email 或線上表單聯絡售後窗口。"),
])
body += section(head("FAQ", "服務常見問題") + fh, "alt")
page("service.html", "服務流程與保固｜bott 台灣授權代理", "bott 台灣服務流程：線上需求、需求訪談、實車丈量、原廠配置規劃與逐項報價、原廠進口安裝、交車教學與在地保固售後。", body, fs)

# ───────────── FAQ ─────────────
fh, fs = faq([
    ("bott 是哪一國的品牌？", "bott 為德國品牌，1930 年創立於德國 Gaildorf，是家族經營的企業集團，於德國、英國、匈牙利設有生產基地。"),
    ("bott vario3 和傳統木作或角鋼貨架有什麼不同？", "bott vario3 為鋁合金與鋼材複合的模組系統，經滿載撞擊測試、可擴充與調整；傳統木作或角鋼多為一次性製作，重量與安全性較難驗證。詳見知識專欄的比較文章。"),
    ("我的車型可以裝嗎？", "bott 原廠支援多數歐系、日系、韓系商用車品牌，請參考「適用車型」頁，或填寫表單由顧問確認。"),
    ("可以只買收納箱或單一配件嗎？", "可以。Systainer³、bottBox、繫固配件等皆可單獨洽購。"),
    ("有標準套件嗎？價格比較好掌握？", "有。Starter 套件 S / M / L 為原廠預配的標準組合，適合想快速導入或車隊標準化的客戶。"),
    ("裝貨架會影響車輛檢驗嗎？", "車廂內部貨架一般不涉及車輛外觀尺寸變更；車頂架、燈具或電力設備則可能涉及相關法規，顧問會於規劃時說明並依規定施工。"),
    ("可以先看實品嗎？", "請透過表單或電話預約，我們會安排說明與展示方式。"),
    ("多台車隊有優惠或專案嗎？", "有車隊方案，適用 5 台以上的企業，提供標準化配置與集中專案管理，請填寫表單洽詢。"),
    ("保固怎麼算？", "原廠產品保固依 bott 原廠條款；台灣安裝施工保固由代理商提供，期間與範圍載明於報價單與保固書。"),
    ("可以開立發票、配合企業採購流程嗎？", "可以，我們配合企業與政府機關的報價、採購與發票流程。"),
])
body = hero("FAQ", "常見問題", "關於 bott 產品、車型、流程與保固，最常被問到的問題。", IMG["drawers"], sub=True, crumbs=[(None, "常見問題")])
body += section(fh)
page("faq.html", "常見問題｜bott 車廂貨架與工具車改裝", "bott 車廂貨架常見問題：品牌來源、與木作角鋼差異、適用車型、Starter 套件、車輛檢驗、車隊方案、保固與發票。", body, fs)

# ───────────── 聯絡我們 ─────────────
body = hero("CONTACT", "聯絡我們・免費規劃諮詢", "填寫需求表單，專人將與您聯繫，安排需求訪談與實車丈量。", IMG["hero"], btns=False, sub=True, crumbs=[(None, "聯絡我們")])
body += section('<div class="grid g3 contact-cards">' +
    feature("TEL", "電話", f'<a href="{SITE["tel_href"]}">{SITE["tel"]}</a>') +
    feature("MAIL", "Email", f'<a href="mailto:{SITE["email"]}">{SITE["email"]}</a>') +
    feature("MAP", "地址", f'<a href="{SITE["map"]}" target="_blank" rel="noopener">{SITE["addr"]}</a>') + "</div>")
body += section(head("INQUIRY FORM", "bott 產品詢問表單", "請盡量填寫車廠、車型、車長與行業，能讓我們更快為您規劃。") +
    f'''<div id="form" class="form-frame"><iframe src="{SITE["form"]}" title="bott 產品詢問表單" loading="lazy"></iframe></div>
<p class="note">若表單無法顯示，請<a href="{SITE["form"]}" target="_blank" rel="noopener">點此另開表單頁面</a>，或直接來電 {SITE["tel"]}。</p>''', "alt")
body += section(head("NEXT", "送出表單之後", "", True) + '<div class="grid g3">' +
    feature("1", "專人聯繫", "顧問以電話或 Email 與您確認需求。") +
    feature("2", "需求訪談・實車丈量", "了解工具與作業動線，量測貨廂。") +
    feature("3", "配置圖與報價", "提供 bott 原廠配置規劃與逐項報價。") + "</div>")
page("contact.html", "聯絡我們｜bott 台灣 免費規劃諮詢", "聯絡 bott 台灣授權代理，填寫產品詢問表單，預約需求訪談與實車丈量，取得 bott vario3 配置規劃與報價。", body)

# ───────────── 隱私權 ─────────────
body = hero("PRIVACY", "隱私權政策", "", IMG["center"], btns=False, sub=True, crumbs=[(None, "隱私權政策")])
body += section(f'''<article class="post">
<p>{SITE["dist_zh"]}（以下稱本公司）為 bott 台灣授權代理，重視您的個人資料保護，並依《個人資料保護法》處理您提供的資料。</p>
<h2>一、蒐集目的與類別</h2><p>本公司透過網站表單、電話與 Email 蒐集您的姓名、聯絡電話、Email、公司名稱、車輛與需求資訊，用於產品諮詢、報價、安裝排程、售後服務與客戶關係維護。</p>
<h2>二、利用期間、地區與對象</h2><p>於蒐集目的存續期間內，在中華民國境內由本公司利用；必要時提供予 bott 原廠或協力安裝廠，以完成您所委託之服務。</p>
<h2>三、第三方表單服務</h2><p>本網站之詢問表單由第三方表單平台提供，資料傳輸與儲存亦受該平台之隱私權政策規範。</p>
<h2>四、您的權利</h2><p>您得依法請求查詢、閱覽、製給複本、補充更正、停止蒐集處理利用或刪除您的個人資料，請來信 <a href="mailto:{SITE["email"]}">{SITE["email"]}</a>。</p>
<h2>五、Cookie</h2><p>本網站可能使用 Cookie 與分析工具以改善瀏覽體驗，您可透過瀏覽器設定拒絕 Cookie。</p>
<p class="muted small">本政策如有修訂，將公告於本頁。</p></article>''')
page("privacy.html", "隱私權政策", "bott 台灣授權代理網站隱私權政策。", body)
