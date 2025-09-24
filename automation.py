from selenium import webdriver
from selenium.webdriver.chrome.service import Service
from selenium.webdriver.common.by import By
from selenium.webdriver.common.keys import Keys
import time
import os
import sys

# ===============================
# ここを書き換えてください
# ===============================
CHROMEDRIVER_PATH = r""  # ← ChromeDriverのパス
GOOGLE_EMAIL = ""             # ← 自分のGoogleメールアドレス
# ===============================

def main():
    try:
        # Chromeオプション
        options = webdriver.ChromeOptions()
        options.add_argument("--incognito")  # シークレットモード
        options.add_argument("--start-maximized")  # 最大化で起動

        # ChromeDriver起動
        driver = webdriver.Chrome(service=Service(CHROMEDRIVER_PATH), options=options)

        # Googleログイン画面を開く
        driver.get("https://accounts.google.com/signin")
        time.sleep(2)

        # メールアドレス自動入力
        email_box = driver.find_element(By.ID, "identifierId")
        email_box.send_keys(GOOGLE_EMAIL)
        email_box.send_keys(Keys.RETURN)
        time.sleep(3)

        # パスワード手動入力
        print("➡ パスワードを手動で入力してください。")

        # ブラウザが閉じてしまわないように待機
        input("➡ Chromeを閉じる場合は Enter を押してください")

    except Exception as e:
        print("❌ エラーが発生しました:", e)
        sys.exit(1)

if __name__ == "__main__":
    main()
