from playwright.sync_api import sync_playwright

url = "https://kawai-hifuka-cl.mdja.jp/index.php?del2=1"

with sync_playwright() as p:
    # Chromium ブラウザをヘッドレスで起動
    browser = p.chromium.launch(headless=True)
    context = browser.new_context()
    page = context.new_page()

    # ページにアクセス
    page.goto(url)

    # 「予約する」ボタンを探す
    try:
        button = page.query_selector("a#ytime")
        if button:
            print("予約ボタン発見！")
            print("リンク先:", button.get_attribute("href"))
        else:
            print("予約ボタンは見つかりませんでした")
    except Exception as e:
        print("ボタン取得中にエラー:", e)

    browser.close()
