import requests
from bs4 import BeautifulSoup

# 予約ページURL
url = "https://kawai-hifuka-cl.mdja.jp/index.php?del2=1"

# セッションを作るとクッキー保持できる
session = requests.Session()

# ページを取得
response = session.get(url)
response.raise_for_status()  # エラーなら例外

# HTML解析
soup = BeautifulSoup(response.text, "html.parser")

# 「予約する」ボタンを探す
# ここでは <a>タグで class="btn" が付いている例を仮定
button = soup.find("a", string="予約する")
if button:
    print("予約ボタン発見！")
    print("リンク先:", button.get("href"))
else:
    print("予約ボタンは見つかりませんでした")
