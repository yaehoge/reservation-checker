import tempfile
from selenium import webdriver
from selenium.webdriver.chrome.options import Options
from selenium.webdriver.common.by import By

url = "https://kawai-hifuka-cl.mdja.jp/index.php?del2=1"

# 一時ディレクトリを作成して一意にする
tmp_dir = tempfile.mkdtemp()

options = Options()
options.headless = True
options.add_argument("--no-sandbox")
options.add_argument("--disable-dev-shm-usage")
options.add_argument(f"--user-data-dir={tmp_dir}")  # ← ここだけでOK
options.add_argument(
    "user-agent=Mozilla/5.0 (Windows NT 10.0; Win64; x64) "
    "AppleWebKit/537.36 (KHTML, like Gecko) "
    "Chrome/116.0.0.0 Safari/537.36"
)
options.add_argument("window-size=1920,1080")

# ここで本物のブラウザっぽくする
options.add_argument(
    "user-agent=Mozilla/5.0 (Windows NT 10.0; Win64; x64) "
    "AppleWebKit/537.36 (KHTML, like Gecko) "
    "Chrome/116.0.0.0 Safari/537.36"
)
# もし必要なら、ウィンドウサイズも指定
options.add_argument("window-size=1920,1080")

driver = webdriver.Chrome(options=options)

try:
    driver.get(url)

    try:
        button = driver.find_element(By.ID, "ytime")
        print("予約ボタン発見！")
        print("リンク先:", button.get_attribute("href"))
    except:
        print("予約ボタンは見つかりませんでした")

finally:
    driver.quit()
