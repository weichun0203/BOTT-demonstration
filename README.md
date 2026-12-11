# bott 台灣官網（草稿）

- `site/`：中文 20 頁；`site/en/`：英文 20 頁（相同檔名）。共用 `site/assets/site.css`，可直接上傳或改套到 WordPress
- 每頁頁首有地球圖示可切換語言（對應到另一語言的同一頁），並已設定 hreflang（zh-Hant-TW / en / x-default）
- `_build/`：產生器。中文內容在 `pages_main / pages_products / pages_info / pages_news.py`，英文在 `pages_en_main / pages_en_info.py`，版型共用字串在 `build.py` 的 `T`。代理商資訊、表單網址、圖片都寫在 `build.py` 最上方的 `SITE` / `IMG`，改完執行：
  `C:\Users\user\AppData\Local\Python\bin\python.exe _build\build_all.py`
- 本機預覽：`node _build/serve.js`，再開 http://localhost:8765

## 頁面
首頁、關於 bott、產品總覽、bott vario3、折疊貨架、Starter 套件、收納系統（Systainer³／bottBox／perfo）、車頂架與梯架、配件、行業方案、適用車型、應用案例、服務與保固、知識專欄（列表＋3 篇文章）、常見問題、聯絡我們（內嵌 Jodoo 表單）、隱私權政策

## 上線前要確認
1. 代理商名稱、電話、地址、Email（目前用輔康的資料）與正式網域（目前暫定 bott.com.tw）
2. 圖片目前直接連到 bott 原廠網站，上線前請向原廠取得授權圖檔並改放在站內
3. 保固年限：原廠條款沒有寫出年限，頁面只寫「依原廠條款＋台灣施工保固，載明於報價單」
4. 撞擊測試：原廠公布的是「滿載 50 km/h、ECE R44 測試程序」，請向原廠取得測試文件
5. 「台灣常見車款」是代理商自己評估的清單，要請原廠確認
6. Logo 目前用文字代替，請換成原廠 Logo 檔
7. 全站沒有點名競品，以規格、車型表、行業頁、案例來做出差異，避免比較廣告的法規風險
8. 英文聯絡頁沿用同一份 Jodoo 中文表單，頁面已提示英文客戶可改用 Email；若要分開統計，可另建英文表單或改用不同的 ext 參數
9. 英文版的代理商英文地址請確認：No. 349-3, Zhongzheng Rd., Shulin Dist., New Taipei City 238, Taiwan
