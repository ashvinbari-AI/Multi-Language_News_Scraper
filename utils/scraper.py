# import pandas as pd
# import requests
# import re
# import os

# from bs4 import BeautifulSoup
# from selenium import webdriver
# from selenium.webdriver.chrome.options import Options

# def clean_text(text):
#     text = re.sub(r'[\x00-\x1F\x7F]', '', text)
#     text = re.sub(r'\s+', ' ', text)
#     return text.strip()

# def contains_leader_name(text, leader):
#     return leader.lower() in text.lower()

# def scrape_news(file_path, leader_name):

#     df = pd.read_excel(file_path)

#     links = df['Link'].dropna().tolist()

#     chrome_options = Options()

#     chrome_options.add_argument("--headless")
#     chrome_options.add_argument("--no-sandbox")
#     chrome_options.add_argument("--disable-dev-shm-usage")

#     driver = webdriver.Chrome(options=chrome_options)

#     extracted = []
#     failed = []

#     for url in links:

#         try:

#             response = requests.get(url, timeout=10)

#             soup = BeautifulSoup(response.text, "html.parser")

#             headline = soup.find("h1")

#             headline = headline.text if headline else "No headline"

#             paragraphs = [p.text for p in soup.find_all("p")]

#             article = " ".join(paragraphs)

#             combined = headline + article

#             if contains_leader_name(combined, leader_name):

#                 extracted.append({
#                     "url": url,
#                     "headline": headline,
#                     "article": article
#                 })

#         except:
#             failed.append(url)

#     driver.quit()

#     txt_output = "output.txt"

#     with open(txt_output, "w", encoding="utf-8") as f:

#         for idx, item in enumerate(extracted, start=1):

#             f.write(f"Article {idx}\n")

#             f.write(f"Title: {item['headline']}\n")

#             f.write(f"URL: {item['url']}\n")

#             f.write(f"{item['article']}\n")

#             f.write("\n" + "="*80 + "\n")

#     failed_output = "failed_links.xlsx"

#     pd.DataFrame({
#         "Failed Links": failed
#     }).to_excel(failed_output, index=False)

#     return txt_output, failed_output

import pandas as pd
import requests
import re
import time
import os

from bs4 import BeautifulSoup
from selenium import webdriver
from selenium.webdriver.chrome.options import Options


# ======================================
# CLEAN TEXT
# ======================================

def clean_text(text):

    text = re.sub(r'[\x00-\x1F\x7F]', ' ', text)

    text = re.sub(r'\s+', ' ', text)

    return text.strip()


# ======================================
# SELENIUM SETUP
# ======================================
from selenium import webdriver
from selenium.webdriver.chrome.options import Options
from selenium.webdriver.chrome.service import Service
from webdriver_manager.chrome import ChromeDriverManager


def create_driver():

    chrome_options = Options()

    chrome_options.add_argument("--headless=new")

    chrome_options.add_argument("--disable-gpu")

    chrome_options.add_argument("--no-sandbox")

    chrome_options.add_argument("--disable-dev-shm-usage")

    chrome_options.add_argument("--window-size=1920,1080")

    chrome_options.add_argument("--disable-notifications")

    chrome_options.add_argument("--disable-popup-blocking")

    chrome_options.add_argument("--ignore-certificate-errors")

    chrome_options.add_argument("--allow-running-insecure-content")

    chrome_options.add_argument("--log-level=3")

    driver = webdriver.Chrome(
        service=Service(
            ChromeDriverManager().install()
        ),
        options=chrome_options
    )

    return driver

# ======================================
# EXTRACT ARTICLE
# ======================================


def extract_article(driver, url):

    try:

        driver.set_page_load_timeout(20)

        driver.get(url)

        time.sleep(3)

        soup = BeautifulSoup(
            driver.page_source,
            "html.parser"
        )

        # Headline
        headline = ""

        for tag in ["h1", "h2", "title"]:

            found = soup.find(tag)

            if found and found.text.strip():

                headline = found.text.strip()

                break

        # Content
        paragraphs = []

        for p in soup.find_all("p"):

            text = p.get_text(" ", strip=True)

            if len(text) > 40:

                paragraphs.append(text)

        article = "\n".join(paragraphs)

        if len(article) < 100:

            return None, None

        return headline, article

    except Exception as e:

        print(f"ERROR scraping {url}")

        print(e)

        return None, None

###################################




def extract_static(url):

    try:

        response = requests.get(
            url,
            timeout=15,
            headers={
                "User-Agent": "Mozilla/5.0"
            }
        )

        soup = BeautifulSoup(
            response.text,
            "html.parser"
        )

        headline = soup.title.text

        paragraphs = [
            p.get_text(" ", strip=True)
            for p in soup.find_all("p")
        ]

        article = "\n".join(paragraphs)

        if len(article) > 100:

            return headline, article

        return None, None

    except:

        return None, None
# ======================================
# MAIN SCRAPER
# ======================================

def scrape_news(file_path):

    df = pd.read_excel(file_path)

    links = df["Link"].dropna().tolist()

    driver = create_driver()

    output_file = "scraped_news.txt"

    with open(output_file, "w", encoding="utf-8") as f:

        for idx, link in enumerate(links, start=1):

            headline, article = extract_article(
                driver,
                link
            )

            if headline and article:

                f.write("\n")

                f.write("=" * 100)

                f.write("\n")

                f.write(f"ARTICLE {idx}\n")

                f.write("=" * 100)

                f.write("\n\n")

                f.write(f"TITLE:\n{headline}\n\n")

                f.write(f"URL:\n{link}\n\n")

                f.write("CONTENT:\n\n")

                f.write(article)

                f.write("\n\n")

    driver.quit()

    return output_file