# real-route-sims

照真實路線做的跑步、單車、登山網頁模擬器。每個遊戲各自一個資料夾，互不依賴。

| 資料夾 | 遊戲 | 內容 |
|---|---|---|
| [`hiking-yunbu/`](hiking-yunbu/) | 《雲步》 | 3D 登山模擬器，17 條真實步道：玉山主峰線、雪山主東峰線、嘉明湖步道、合歡主峰與東峰、七星山、象山、加里山、馬那邦山、能高越嶺古道西段、翠峰湖，以及六條國外路線（含富士山吉田路線） |

## 怎麼玩《雲步》

1. 下載整個 repo（Code → Download ZIP，或 `git clone`）。
2. 用瀏覽器打開 `hiking-yunbu/index.html`。需要網路，因為 three.js 從 jsDelivr 載入。

- 手機（直向）：左下拖曳走路，右邊拖曳轉頭，「沿步道走」會自動前進。
- 電腦：WASD 走、Shift 快走、F 切換沿步道走、滑鼠拖曳轉頭。

## 《雲步》的檔案

- `index.html`：遊戲本體。
- `routes.js`：17 條路線的設定。
- `data.js`、`data/`：各路線的地形和步道資料。
- `tools/`：產生資料和歷次改版用的腳本，玩遊戲不需要。
- `使用說明.md`：操作、設定和每次改版的紀錄。裡面提到的 `yunbu-compare/`、`yunbu-routes/` 是製作時的對照圖和測試檔，沒有放進這個 repo。

## 資料來源

地形來自 AWS Open Data Terrain Tiles。嘉明湖的步道走向和湖岸輪廓、合歡主峰與東峰的步道和公路走向、富士山吉田路線的步道走向 © OpenStreetMap 貢獻者（ODbL）。各路線的步道和里程來源寫在 `routes.js` 的 `credit`。

遊戲路線和造型只供娛樂，不能當作實際登山的導航。
