from selenium import webdriver
from selenium.webdriver.chrome.options import Options
from selenium.webdriver.common.by import By

# 予約ページURL
url = "https://kawai-hifuka-cl.mdja.jp/index.php?del2=1"

# Chromeをヘッドレスモードで起動
options = Options()
options.headless = True  # GUIなし
options.add_argument("--no-sandbox")  # Render等のLinux環境向け
options.add_argument("--disable-dev-shm-usage")

driver = webdriver.Chrome(options=options)

try:
    # ページアクセス
    driver.get(url)

    # ページ読み込み後にボタンを探す
    try:
        button = driver.find_element(By.ID, "ytime")
        print("予約ボタン発見！")
        print("リンク先:", button.get_attribute("href"))
    except:
        print("予約ボタンは見つかりませんでした")

finally:
    driver.quit()
