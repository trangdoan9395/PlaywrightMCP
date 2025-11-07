import pandas as pd
from playwright.sync_api import sync_playwright
from .actions import perform_action

def run_pipeline(testcase_path: str):
    # Đọc file CSV
    df = pd.read_csv(testcase_path)

    with sync_playwright() as p:
        browser = p.chromium.launch(headless=False)
        page = browser.new_page()

        for _, row in df.iterrows():
            action = row["action"]
            locator = row["locator"] if not pd.isna(row["locator"]) else None
            value = row["value"] if not pd.isna(row["value"]) else None
            print(f"👉 Running step: {action} {locator or ''} {value or ''}")
            perform_action(page, action, locator, value)

        browser.close()