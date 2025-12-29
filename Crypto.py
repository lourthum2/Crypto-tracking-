# 💹 Cryptocurrency Price Tracker (Save to Desktop + Open in Excel)
# By Lourthu Mary 😊

from selenium import webdriver
from selenium.webdriver.chrome.service import Service
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from webdriver_manager.chrome import ChromeDriverManager
import pandas as pd
import time
from datetime import datetime
import os
import subprocess

# Step 1: Setup Chrome WebDriver
options = webdriver.ChromeOptions()
# If you want to see the browser, remove the comment from the next line:
# options.add_argument("--headless")
options.add_argument("--no-sandbox")
options.add_argument("--disable-dev-shm-usage")

driver = webdriver.Chrome(service=Service(ChromeDriverManager().install()), options=options)

def scrape_data():
    url = "https://coinmarketcap.com/"
    driver.get(url)

    # Wait until table loads (max 15 seconds)
    try:
        WebDriverWait(driver, 15).until(
            EC.presence_of_element_located((By.XPATH, '//table[contains(@class,"cmc-table")]'))
        )
    except:
        print("⚠️ Timeout: Page took too long to load.")
        return []

    coins = []
    rows = driver.find_elements(By.XPATH, '//table[contains(@class,"cmc-table")]/tbody/tr')[:10]

    for row in rows:
        try:
            name = row.find_element(By.XPATH, './/p[contains(@class,"coin-item-symbol")]').text
            price = row.find_element(By.XPATH, './/div[contains(@class,"price")]//span').text
            change_24h = row.find_element(By.XPATH, './/td[5]').text
            market_cap = row.find_element(By.XPATH, './/td[7]').text

            coins.append({
                "Time": datetime.now().strftime("%Y-%m-%d %H:%M:%S"),
                "Coin": name,
                "Price": price,
                "24h Change": change_24h,
                "Market Cap": market_cap
            })
        except Exception as e:
            print("Error extracting data:", e)

    return coins


print("🔄 Fetching cryptocurrency data...\n")

data = scrape_data()
df = pd.DataFrame(data)

# Step 2: Save to Desktop
desktop_path = os.path.join(os.path.expanduser("~"), "Desktop", "crypto_data.csv")
df.to_csv(desktop_path, index=False)
driver.quit()

if os.path.exists(desktop_path):
    print(f"✅ File created successfully on Desktop: {desktop_path}")
    # Step 3: Try to open in Excel automatically
    try:
        subprocess.Popen(["excel", desktop_path])
        print("📂 Excel file opening automatically...")
    except:
        print("⚠️ Couldn't open Excel automatically. Please open the file manually.")
else:
    print("❌ File not created! Check permissions or folder path.")
