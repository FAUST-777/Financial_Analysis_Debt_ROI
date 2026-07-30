# Financial_Analysis_Debt_ROI 投資工具分析

分析市場上主要投資理財工具的報酬、風險與費用，核心命題：**房屋轉貸出來的資金（本質是負債，資金成本約 2.3%/年）該怎麼投**，以及破解銀行理專「6% 報酬」話術。

## 資料來源

主資料在 Google Sheet（本 repo 的 `data/` 為備份快照）：
https://docs.google.com/spreadsheets/d/1CFP186T6__YteDBnRqzPBwmV1BPmkHrks9_ql97vM1s/

## 分頁結構

| 分頁 | 內容 |
|---|---|
| 判斷邏輯 | 四個評估維度：資金自由流動、投資報酬、失敗風險、持有時間長短 |
| 1.總覽比較表 | 23 種工具的年化報酬、風險事件、買入/持有/賣出費用、流動性、白話點評 |
| 2.費用成本解析 | 各通路買賣成本（券商、複委託、海外券商、銀行 vs 基金平台、後收型陷阱） |
| 3.銀行說6%拆解 | 理專話術逐一破解＋簽約前必問 7 個問題 |
| 4.歷史案例對照 | 2000 網路泡沫～2022 股債雙殺的崩盤事件與教訓 |
| 5.轉貸投資試算 | 以 300 萬示範，損益兩平線 = 稅後扣費報酬 > 2.32% |
| 6.重點結論與來源 | 條列結論與資料來源 |
| 7.指數勝過主動基金的證據 | SPIVA 記分卡等實證 |
| 8.統一比對表 | 全部 23 種標的 × 六維度統一比對（流動性/風險/報酬/持有時間/成長性/月波動率） |

## 目錄

```
data/      Google Sheet 備份（xlsx + 每分頁一個 CSV，UTF-8-BOM 可直接用 Excel 開）
scripts/   add_comparison_sheet.py  建立/覆蓋「8.統一比對表」分頁
           export_sheet.py          備份全部分頁到 data/
```

## 腳本使用

需要 Google 服務帳戶金鑰（不在 repo 內），且試算表已共用給該服務帳戶：

```bash
pip install google-auth google-api-python-client
python scripts/export_sheet.py          # 備份
python scripts/add_comparison_sheet.py  # 重建統一比對表
```

## 重要提醒

- 資料時點 2026/7；近 10 年股票報酬受 AI 多頭墊高，勿直接線性外推。
- 「配息率 ≠ 報酬率」；費用是唯一保證發生的事。
- 本 repo 僅為個人研究筆記，不構成投資建議。
