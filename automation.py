from playwright.sync_api import sync_playwright

def run():
    with sync_playwright() as p:
        browser = p.chromium.launch(headless=False)  # mở trình duyệt thật
        page = browser.new_page()

        # Truy cập trang
        page.goto("https://opensource-demo.orangehrmlive.com/web/index.php/auth/login")

        # Đợi input hiển thị và đăng nhập
        page.fill('input[name="username"]', "Admin")
        page.fill('input[name="password"]', "admin123")
        page.click('button[type="submit"]')

        # Đợi trang chính load
        page.wait_for_selector('text=Dashboard')

        # Chuyển đến module Recruitment
        page.click('a[href*="recruitment/viewCandidates"]')

        # Đợi trang candidates load
        page.wait_for_selector('text=Candidates')

        # Screenshot lại kết quả
        page.screenshot(path="candidates_page.png")

        print("✅ Automation chạy xong! Ảnh đã lưu: candidates_page.png")

        browser.close()

if __name__ == "__main__":
    run()