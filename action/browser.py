from playwright.sync_api import sync_playwright
import os

def run_playwright_action(action, selector=None, text=None, url=None):
    with sync_playwright() as p:
        browser = p.chromium.launch(headless=False)
        page = browser.new_page()

        if url:
            page.goto(url)

        if action == "click" and selector:
            page.click(selector)
        elif action == "type" and selector and text:
            page.fill(selector, text)
        elif action == "screenshot":
            path = os.path.join(os.getcwd(), "screenshot.png")
            page.screenshot(path=path)
            browser.close()
            return {"status": "done", "screenshot": path}

        browser.close()
        return {"status": "done", "action": action}