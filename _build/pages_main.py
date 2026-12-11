# -*- coding: utf-8 -*-
from build import *
set_lang("zh")

# ───────────── 首頁 ─────────────
inds = [
    ("industries.html#trade", "01", "水電・空調・裝修", "電工、冷凍空調、衛浴、木作與油漆師傅，工具與耗材分格到位。"),
    ("industries.html#service", "02", "設備維修・技術服務", "電梯、機械、充電樁與醫療設備維修，零件與儀器一目了然。"),
    ("industries.html#public", "03", "公共服務・救援", "消防、救護、警政與公用事業，緊急裝備固定可靠。"),
    ("industries.html#lastmile", "04", "快遞・物流・配送", "折疊貨架空車可放大件、滿載可分層，一車兩用。"),
]
body = hero("GERMAN VAN RACKING SINCE 1930",
            "德國百年工藝，<br>打造您的行動工作站",
            "bott vario3 車廂貨架系統——輕量鋁合金模組、滿載撞擊測試、依行業與車型量身配置。台灣授權代理，從規劃、進口、安裝到售後一次到位。",
            IMG["hero"])
body += f'''<div class="wrap" style="margin-bottom:24px"><div class="stats">
<div class="stat"><b>1930</b><span>德國 Gaildorf 創立，近百年家族企業</span></div>
<div class="stat"><b>30+</b><span>國家設有子公司與合作夥伴</span></div>
<div class="stat"><b>70 kg</b><span>vario3 全伸出抽屜單格最高承重</span></div>
<div class="stat"><b>50 km/h</b><span>滿載車輛撞擊測試驗證</span></div>
</div></div>'''

body += section(head("WHY BOTT", "為什麼專業車隊選擇 bott？", "不只是貨架，而是一套經過驗證的行動工作空間系統。規格公開、數字透明，讓您在採購前就看得清楚。", True) +
    '<div class="grid g4">' +
    feature("01", "德國原廠・歐洲製造", "1930 年創立，於德國、英國、匈牙利自有工廠生產，品質符合 ISO 9001 / ISO 14001。") +
    feature("02", "滿載撞擊測試", "車輛滿載以 50 km/h 撞擊測試，抽屜鎖定、貨物不飛出，保護駕駛與乘客。") +
    feature("03", "輕量模組・可擴充", "鋁合金與鋼材複合模組，依工作需求自由組合；換車時可評估移轉沿用。") +
    feature("04", "規格透明・逐項報價", "公開承重與尺寸規格，提供配置圖與逐項報價，每一個模組都看得到。") +
    "</div>")

body += section(head("PRODUCT SYSTEM", "bott 產品系統", "從整車貨架到單一收納箱，依您的工作型態挑選。") +
    '<div class="grid g3">' +
    card("bott-vario3.html", IMG["vario3"], "bott vario3 車廂貨架", "抽屜、層架、地板下模組與內襯的完整模組系統，iF 設計獎肯定。", ["旗艦系統"]) +
    card("folding-shelves.html", IMG["fold_parcel"], "折疊貨架", "氣壓彈簧輔助單手收折，快遞、物流、補貨車一車兩用。", ["物流配送"]) +
    card("starter-packages.html", IMG["starterM"], "Starter 入門套件 S/M/L", "依車長預先配好的標準套件，選擇簡單、報價快速。", ["快速上手"]) +
    card("cases-storage.html", IMG["systainer_use"], "Systainer³・bottBox・perfo", "可堆疊工具箱、零件盒與穿孔掛板，從車上到工地一路帶著走。", ["收納"]) +
    card("roof-racks.html", IMG["ultiloader"], "車頂架與 ULTILoader", "陽極處理鋁合金車頂架，梯子降到腰部高度輕鬆取放。", ["車頂"]) +
    card("accessories.html", IMG["airline"], "繫固・電力・車內配件", "Airline 導軌、C-Lash、照明、逆變器、CarOffice 等。", ["配件"]) +
    "</div>", "alt")

IND_IMG = {"industries.html#trade": IMG["systainer_use"], "industries.html#service": IMG["drawers"], "industries.html#public": IMG["fire"], "industries.html#lastmile": IMG["fold_parcel"]}
body += section(head("INDUSTRIES", "依行業規劃，而不是一套用到底", "每個行業的工具、耗材與作業動線都不同。bott 依行業提供經驗證的配置方案。") +
    '<div class="hcards">' + "".join(f'<a class="hcard" href="{h}"><img src="{IND_IMG[h]}" alt="{t}" loading="lazy"><div class="body"><h3>{t}</h3><p>{d}</p><span class="more">→</span></div></a>' for h, ic, t, d in inds) + "</div>")

body += f'''<section class="block dark"><div class="wrap"><div class="split">
<div><span class="eyebrow">VEHICLES</span><h2>多數歐系、日系、韓系商用車皆可評估</h2>
<p class="lead">bott 原廠針對 Ford、Mercedes-Benz、Volkswagen、Renault、Peugeot、Citroën、Fiat、Opel、Toyota、Hyundai、Kia、IVECO、MAN 等品牌提供車型專屬方案。台灣常見的 Transit、Sprinter、Crafter、Hiace 等車款，歡迎預約實車評估。</p>
<div class="btns"><a class="btn" href="vehicles.html">查看適用車型</a></div></div>
<img src="{IMG["sprinter"]}" alt="Mercedes-Benz 大型廂型車 bott 改裝" loading="lazy"></div></div></section>'''

body += section(head("HOW WE WORK", "六步驟，從需求到交車", "", True) + steps(), "alt")

body += section(head("KNOWLEDGE", "知識專欄") + '<div class="grid g3">' +
    card("article-van-racking-guide.html", IMG["drawers"], "商用車貨架怎麼選？鋁合金模組 vs 傳統木作・角鋼", "從重量、安全、空間與保值四個面向比較。", ["選購指南"]) +
    card("article-crash-safety.html", IMG["sprinter2"], "車內貨架為什麼要做撞擊測試？", "急煞時後廂工具的衝擊力有多大？改裝前該問的 3 個問題。", ["安全"]) +
    card("article-last-mile.html", IMG["fold_sprinter"], "快遞物流車的空間效率：折疊貨架實用指南", "大件與小包裹混載，如何一車兩用？", ["物流"]) +
    "</div>")

page("index.html", "bott 台灣｜德國 bott vario3 車廂貨架・工具車改裝 授權代理",
     "德國 bott 台灣授權代理。bott vario3 車廂貨架系統，輕量鋁合金模組、滿載 50 km/h 撞擊測試，依行業與車型量身規劃工具車、工程車、物流車改裝。免費規劃諮詢。", body)

# ───────────── 關於 ─────────────
miles = [("1930", "Wilhelm Bott 於德國 Gaildorf 創立機械工坊。"), ("1969", "推出工作坊設備產品線。"),
         ("1976–1983", "陸續成立法國、英國合作、義大利據點。"), ("1992", "匈牙利生產基地啟用。"),
         ("2000", "推出 bott vario 車廂改裝系列。"), ("2010", "第二代 bott vario2 上市。"),
         ("2019", "第三代 bott vario3 上市。"), ("2020", "bott vario3 榮獲 iF Design Award。"),
         ("2023", "Gaildorf-Münster 客戶中心開幕。"), ("2025", "併購英國 Van Guard Accessories，強化車頂與梯架方案。")]
tl = '<div class="grid g2">' + "".join(f'<div class="feature"><div class="ic" style="width:auto;padding:0 10px">{y}</div><p>{t}</p></div>' for y, t in miles) + "</div>"
body = hero("ABOUT BOTT", "近百年的德國家族企業<br>專注打造高效率工作空間", "bott 自 1930 年起為專業工作者設計工作環境，從工廠作業台到車廂貨架，核心只有一個：讓空間與時間發揮最大價值。", IMG["center"], sub=True, crumbs=[(None, "關於 bott")])
body += section(f'''<div class="split"><div>{head("WHO WE ARE", "bott. mastering space and time.")}
<p>bott（Bott GmbH &amp; Co. KG）總部位於德國 Gaildorf，是一家家族經營的企業集團。2024 年集團約有 <b>1,600 名員工</b>、年營業額約 <b>2.48 億歐元</b>，透過自有子公司與合作夥伴網絡在 <b>30 多個國家</b>提供服務。</p>
<p>集團四大事業單位涵蓋車輛改裝（Vehicle Conversion）、工作空間與儲物、電子實驗室工作站，以及組裝與測試工作站。其中車輛改裝的 bott vario 系列自 2000 年推出，如今已發展到第三代 bott vario3。</p>
{checks(["德國、英國、匈牙利自有生產基地——Quality Made in Europe", "產品品質依 DIN EN ISO 9001 與 ISO 14001 管理", "bott vario3 獲 iF Design Award；bottBox 獲 iF 與 Red Dot 設計獎", "2025 年起推動集團永續策略：綠色據點、永續產品設計、負責任供應鏈"])}</div>
<img src="{IMG["history"]}" alt="1930 年 bott 創立" loading="lazy"></div>''')
body += section(head("MILESTONES", "品牌里程碑") + tl, "alt")
body += section(f'''<div class="split rev"><div>{head("BOTT TAIWAN", "台灣授權代理：原廠系統 × 在地服務")}
<p>bott 台灣由 <b>{SITE["dist_zh"]}</b> 擔任授權代理，負責產品進口、規劃設計、安裝施工與在地售後。我們相信，好的車廂改裝不只是把貨架裝上車，而是從了解您的工作開始。</p>
{checks(["依行業與作業動線規劃，不賣制式品", "公開產品規格，提供配置圖與逐項報價", "原廠模組進口、受訓技師施工", "在地保固與售後窗口，報修有人接"])}
<div class="btns"><a class="btn" href="service.html">了解服務流程</a><a class="btn ghost" href="contact.html#form">聯絡我們</a></div></div>
<img src="{IMG["partner"]}" alt="bott 小型廂型車改裝" loading="lazy"></div>''')
page("about.html", "關於 bott｜1930 年創立的德國車廂改裝品牌", "bott 1930 年創立於德國 Gaildorf，員工約 1,600 人、服務 30 多國，bott vario3 獲 iF 設計獎。了解 bott 品牌歷史與台灣授權代理服務。", body)

# ───────────── 產品總覽 ─────────────
body = hero("PRODUCTS", "bott 產品系統總覽", "一套系統，多種組合。從整車貨架、物流折疊架到單一收納箱，依車型與工作型態搭配。", IMG["vario3"], sub=True, crumbs=[(None, "產品系統")])
body += section(head("PRODUCT LINEUP", "主力產品") + '<div class="grid g3">' +
    card("bott-vario3.html", IMG["vario3"], "bott vario3 車廂貨架系統", "旗艦模組系統：全伸出抽屜（最高 70 kg）、層架、地板下模組（滑軌 200 kg）、內襯與照明。", ["旗艦", "全行業"]) +
    card("folding-shelves.html", IMG["fold_transit"], "折疊貨架", "氣壓彈簧與阻尼設計單手收折，三種深度、可疊三層，搭配 LED 燈條與繫固系統。", ["物流", "配送"]) +
    card("starter-packages.html", IMG["starterL"], "Starter 入門套件", "S / M / L 三種預配套件，依車長選擇，快速導入 bott 系統。", ["入門", "車隊"]) +
    "</div>")
body += section(head("STORAGE & ACCESSORIES", "收納與配件") + '<div class="grid g3">' +
    card("cases-storage.html", IMG["sysL"], "Systainer³・bottBox・perfo", "可堆疊工具箱（單箱 20 kg）、零件盒、38.1 mm 標準格距穿孔掛板。", ["收納"]) +
    card("roof-racks.html", IMG["roof"], "車頂架與 ULTILoader 梯架", "陽極處理鋁合金車頂架、空氣力學外型；梯架可降至腰部高度。", ["車頂"]) +
    card("accessories.html", IMG["light"], "繫固・電力照明・車內配件", "Airline 導軌、C-Lash、載貨網、LED 照明、逆變器、CarOffice、bottTainer。", ["配件"]) +
    "</div>", "alt")
body += section(head("COMPARE", "產品比較", "不確定哪一個適合？先看這張表，或直接讓顧問幫您規劃。") + spec([
    ["bott vario3", "全方位行動工作站", "水電、空調、維修、技術服務", "抽屜・層架・地板下模組・內襯", "依車型與行業客製"],
    ["折疊貨架", "大件／小件混載", "快遞、物流、補貨、配送", "氣壓輔助收折、三種深度", "依車型選配"],
    ["Starter 套件", "快速導入", "小型團隊、車隊標準化", "S / M / L 預配", "標準套件"],
    ["Systainer³ 等收納", "工具帶著走", "全行業", "可堆疊、與 T-LOC 相容", "單品加購"],
    ["車頂架・梯架", "長料與梯子", "水電、電信、裝修", "鋁合金、ULTILoader", "依車型"],
], ["產品", "定位", "適合行業", "特色", "配置方式"]))
page("products.html", "產品系統總覽｜bott vario3・折疊貨架・收納・車頂架", "bott 產品系統總覽：bott vario3 車廂貨架、折疊貨架、Starter 套件、Systainer³ 收納箱、車頂架與 ULTILoader 梯架、繫固與電力配件。", body)
