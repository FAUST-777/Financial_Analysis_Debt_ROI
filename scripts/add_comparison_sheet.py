"""
在「投資工具分析」Google Sheet 新增『8.統一比對表』分頁。

橫向維度：資金流動自由性 / 風險高低 / 投資報酬率 / 適合持有時間長短 / 歷年成長性 / 歷年每月波動率
直向：總覽比較表中的全部 23 種投資理財標的物。

使用方式：
  pip install google-auth google-api-python-client
  python add_comparison_sheet.py
"""

from google.oauth2.service_account import Credentials
from googleapiclient.discovery import build

SPREADSHEET_ID = '1CFP186T6__YteDBnRqzPBwmV1BPmkHrks9_ql97vM1s'
SERVICE_ACCOUNT_JSON = '/Users/willielin/MS_New_BA/service_account_key.json'
SHEET_TITLE = '8.統一比對表'

HEADER = ['大類', '投資標的', '資金流動自由性', '風險高低', '投資報酬率(長期年化)',
          '適合持有時間長短', '歷年成長性(近10年年化)', '歷年每月波動率(月報酬標準差,估)']

ROWS = [
    ['存款', '台幣活存 / 數位帳戶高利活存', '極高(隨時動用)', '極低', '0.5~2%', '不限(緊急預備金)', '近乎 0(利率 0.3~1%)', '≈0%'],
    ['存款', '台幣定存(一年期)', '高(解約利息打8折)', '極低', '約 1.7%', '3個月~1年', '約 0.8~1.7%', '≈0%'],
    ['存款', '美元定存(一年期)', '中高(解約損利息+換匯)', '低~中(匯率風險)', '1.8~2.8%(未計匯率)', '1年', '利率約 2%,但匯率 5 年 27.5~33 波動', '約 1.5%(隨美元匯率)'],
    ['保險', '台幣利變型壽險(儲蓄險)', '極低(鎖 6 年起,提前解約虧本金)', '低(但解約必虧)', '第6年 IRR 約 0.85%、第10年約 1.x%', '10年以上', 'IRR 長期低於定存', '≈0%(帳面無市價,解約損失另計)'],
    ['台股', '台股個股', '高(大型股)', '極高(個股可能歸零)', '大盤含息 8~13%;個股 -100%~數倍', '3~10年以上', '依個股天差地遠', '約 8~15%+(依個股)'],
    ['台股', '市值型 ETF:0050 / 006208', '高', '高(2008 約 -58%)', '長期約 8~12%(2004至今 12.8%)', '10年以上', '近10年 16~20%(AI 多頭墊高,勿當常態)', '約 5~6%'],
    ['台股', '高股息 ETF:0056 / 00878 / 00919', '高', '中高(空頭照跌且可能減配)', '配息 6~7.5%;總報酬長期通常輸市值型', '5年以上', '近3年 +80~102%(極端值非常態)', '約 4~5%'],
    ['美股', '美國大盤 ETF:VOO / VTI', '高(美股交易時段)', '高(2008 -57%、2022 -25%)', '長期(1957~2025)約 10.4%', '10年以上', '近10年約 15%', '約 4.3%'],
    ['美股', '全球分散 ETF:VT', '高(美股交易時段)', '中高(分散但仍是股票)', '長期約 8~10%', '10年以上', '近10年約 12.3%', '約 4%'],
    ['美股', '科技成長 ETF:QQQ', '高(美股交易時段)', '極高(2000 -83%、2022 -33%)', '長期約 10~13%', '10年以上', '近10年約 20.5%', '約 5.5%'],
    ['債券', '短天期美債:SHY / 美元貨幣基金', '高', '極低(利率風險極小)', '目前配息約 3.7%', '數月~2年', '近10年約 1.7%', '約 0.4%'],
    ['債券', '美國綜合投資級債:BND / AGG', '高', '低(但 2022 -13%)', '目前配息約 4.0%', '3~10年', '近10年僅約 1.4%', '約 1.2%'],
    ['債券', '長天期美債:TLT / 00679B', '高', '高(利率風險堪比股票,2022 -31%)', '目前配息 4.2~4.9%', '看利率週期,不是安全資產', '近10年年化約 -2.2%', '約 3.5~4.5%'],
    ['債券', '投資級公司債:00720B 等', '高', '中(信用+利率風險)', '目前殖利率 5.2~5.7%', '3~7年', '近10年約 2~3%', '約 2%'],
    ['債券', '非投資級債(高收益債)', '中高', '高(B級10年累積違約 27.8%)', '目前殖利率約 7%(利差歷史偏窄)', '不建議長抱', '近10年約 4%(2008 曾 -30%)', '約 2.5~3%'],
    ['基金', '主動式股票基金(銀行通路)', '中(贖回 3~7 天+通路費用)', '高(跟股市)+經理人風險', '多數長期輸對應指數 1~2%/年', '10年以上(但費用持續侵蝕)', '近10年多數落後指數(SPIVA:10年 84~94% 輸)', '約 4~5%'],
    ['基金', '月配息基金(如聯博全球非投等債 AT)', '中(贖回數天)', '中高(配息可能來自本金)', '配息率 7.4%≠報酬;10年年化約 4%', '不建議(費用+本金配息)', '10年含息總報酬僅 +48%', '約 2%'],
    ['保險', '目標到期債保單', '極低(鎖 6 年,提前解約付違約金)', '中(舊制可裝 40% 非投等債)', '宣稱 4.8% → 扣費後實質 IRR 約 3.92%', '6年(被迫鎖滿)', '無市價,到期一次結算', '無市價(資金鎖定)'],
    ['保險', '類全委投資型保單(月撥回)', '低(解約費用高)', '中高(撥回可能是本金)', '撥回 5~6%≠報酬;約 80% 帳戶輸大盤', '不建議', '多數長期落後大盤', '約 2~3%'],
    ['其他', '結構型商品(連動債後繼者)', '極低(閉鎖 6~12 月,提前贖回罰 3~8%)', '中~極高(視條款;發行商倒閉風險)', '條件式報酬,上有封頂下不保底', '持有至到期', '無成長軌跡(公式決定)', '無市價(條件式)'],
    ['其他', '機器人理財(國泰智能投資等)', '中高(贖回數天)', '中(依股債配置)', '約 4~8%(依配置,扣費後)', '5年以上', '依組合約 4~8%', '約 2~4%'],
    ['其他', '黃金(GLD / 黃金存摺)', '高', '中高(無孳息,波動不小)', '長期約 7~9%', '10年以上(資產配置角色)', '近10年約 11.2%、近20年約 9.1%', '約 4.5%'],
    ['其他', '台灣 REITs', '中(成交量偏低)', '中', '殖利率 1.9~4%', '5年以上', '近10年約 2~4%', '約 2~3%'],
]

NOTES = [
    [],
    ['【說明】'],
    ['1. 「歷年每月波動率」= 月報酬率標準差的估計值,依各標的近 10 年歷史資料概算;數字越大,單月上下震盪越劇烈。'],
    ['2. 「歷年成長性」以近 10 年年化報酬為主;2016~2026 為 AI 多頭大行情,股票類數字明顯高於長期均值,勿直接線性外推。'],
    ['3. 流動性/風險等級為五級制:極低、低、中、高、極高。資料時點:2026/7,與「1.總覽比較表」同步。'],
    ['4. 對照「判斷邏輯」分頁四維度:資金自由流動→資金流動自由性;投資報酬→投資報酬率+歷年成長性;失敗風險→風險高低+每月波動率;持有時間長短→適合持有時間長短。'],
]


def main():
    creds = Credentials.from_service_account_file(
        SERVICE_ACCOUNT_JSON, scopes=['https://www.googleapis.com/auth/spreadsheets'])
    svc = build('sheets', 'v4', credentials=creds)

    meta = svc.spreadsheets().get(spreadsheetId=SPREADSHEET_ID).execute()
    existing = {s['properties']['title']: s['properties']['sheetId'] for s in meta['sheets']}

    if SHEET_TITLE in existing:
        sheet_id = existing[SHEET_TITLE]
        print(f'分頁已存在(sheetId={sheet_id}),覆蓋內容')
        svc.spreadsheets().values().clear(
            spreadsheetId=SPREADSHEET_ID, range=f"'{SHEET_TITLE}'").execute()
    else:
        resp = svc.spreadsheets().batchUpdate(
            spreadsheetId=SPREADSHEET_ID,
            body={'requests': [{'addSheet': {'properties': {
                'title': SHEET_TITLE,
                'gridProperties': {'rowCount': 60, 'columnCount': 10},
            }}}]}).execute()
        sheet_id = resp['replies'][0]['addSheet']['properties']['sheetId']
        print(f'已新增分頁 sheetId={sheet_id}')

    values = [HEADER] + ROWS + NOTES
    svc.spreadsheets().values().update(
        spreadsheetId=SPREADSHEET_ID, range=f"'{SHEET_TITLE}'!A1",
        valueInputOption='RAW', body={'values': values}).execute()
    print(f'已寫入 {len(values)} 列')

    fmt = [
        {'repeatCell': {  # 標題列:粗體+底色+白字
            'range': {'sheetId': sheet_id, 'startRowIndex': 0, 'endRowIndex': 1,
                      'startColumnIndex': 0, 'endColumnIndex': len(HEADER)},
            'cell': {'userEnteredFormat': {
                'textFormat': {'bold': True, 'foregroundColor': {'red': 1, 'green': 1, 'blue': 1}},
                'backgroundColor': {'red': 0.22, 'green': 0.33, 'blue': 0.55},
                'verticalAlignment': 'MIDDLE', 'wrapStrategy': 'WRAP'}},
            'fields': 'userEnteredFormat(textFormat,backgroundColor,verticalAlignment,wrapStrategy)'}},
        {'repeatCell': {  # 內容列:自動換行
            'range': {'sheetId': sheet_id, 'startRowIndex': 1, 'endRowIndex': 1 + len(ROWS),
                      'startColumnIndex': 0, 'endColumnIndex': len(HEADER)},
            'cell': {'userEnteredFormat': {'wrapStrategy': 'WRAP', 'verticalAlignment': 'TOP'}},
            'fields': 'userEnteredFormat(wrapStrategy,verticalAlignment)'}},
        {'updateSheetProperties': {  # 凍結標題列+前兩欄
            'properties': {'sheetId': sheet_id,
                           'gridProperties': {'frozenRowCount': 1, 'frozenColumnCount': 2}},
            'fields': 'gridProperties.frozenRowCount,gridProperties.frozenColumnCount'}},
        {'updateDimensionProperties': {  # 欄寬
            'range': {'sheetId': sheet_id, 'dimension': 'COLUMNS', 'startIndex': 0, 'endIndex': 1},
            'properties': {'pixelSize': 55}, 'fields': 'pixelSize'}},
        {'updateDimensionProperties': {
            'range': {'sheetId': sheet_id, 'dimension': 'COLUMNS', 'startIndex': 1, 'endIndex': 2},
            'properties': {'pixelSize': 220}, 'fields': 'pixelSize'}},
        {'updateDimensionProperties': {
            'range': {'sheetId': sheet_id, 'dimension': 'COLUMNS', 'startIndex': 2, 'endIndex': len(HEADER)},
            'properties': {'pixelSize': 190}, 'fields': 'pixelSize'}},
    ]
    svc.spreadsheets().batchUpdate(spreadsheetId=SPREADSHEET_ID,
                                   body={'requests': fmt}).execute()
    print('格式設定完成')


if __name__ == '__main__':
    main()
