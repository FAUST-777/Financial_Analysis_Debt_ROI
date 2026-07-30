"""
把 Google Sheet 全部分頁備份到 repo 的 data/ 資料夾(xlsx + 每分頁一個 CSV)。

使用方式:
  pip install google-auth google-api-python-client
  python export_sheet.py
"""

import csv
import os
import urllib.request

from google.oauth2.service_account import Credentials
from googleapiclient.discovery import build

SPREADSHEET_ID = '1CFP186T6__YteDBnRqzPBwmV1BPmkHrks9_ql97vM1s'
SERVICE_ACCOUNT_JSON = '/Users/willielin/MS_New_BA/service_account_key.json'
DATA_DIR = os.path.join(os.path.dirname(__file__), '..', 'data')


def main():
    os.makedirs(DATA_DIR, exist_ok=True)

    url = f'https://docs.google.com/spreadsheets/d/{SPREADSHEET_ID}/export?format=xlsx'
    urllib.request.urlretrieve(url, os.path.join(DATA_DIR, 'investment_tools_analysis.xlsx'))
    print('xlsx 已下載')

    creds = Credentials.from_service_account_file(
        SERVICE_ACCOUNT_JSON, scopes=['https://www.googleapis.com/auth/spreadsheets.readonly'])
    svc = build('sheets', 'v4', credentials=creds)
    meta = svc.spreadsheets().get(spreadsheetId=SPREADSHEET_ID).execute()

    for s in meta['sheets']:
        title = s['properties']['title']
        resp = svc.spreadsheets().values().get(
            spreadsheetId=SPREADSHEET_ID, range=f"'{title}'").execute()
        rows = resp.get('values', [])
        safe = title.replace('/', '_')
        path = os.path.join(DATA_DIR, f'{safe}.csv')
        with open(path, 'w', newline='', encoding='utf-8-sig') as f:
            csv.writer(f).writerows(rows)
        print(f'{title}: {len(rows)} 列 → {safe}.csv')


if __name__ == '__main__':
    main()
