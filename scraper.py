import sys
import requests
from bs4 import BeautifulSoup
from urllib.parse import urljoin
from selenium import webdriver
from selenium.webdriver.chrome.options import Options
from selenium.webdriver.chrome.service import Service
from webdriver_manager.chrome import ChromeDriverManager
import time

# Fist let's create a crawler class which would contain all the desired methods to crawl the webpage.
class My_WebCrawler:
    # Constructor for initializing the crawler.
    def __init__(self, url):
        self.url = url
        self.soup = None
        self.first_load_the_page()

    def first_load_the_page(self):
        try:
            # First try normal request (fast)
            response = requests.get(self.url, timeout=10)
            response.raise_for_status()

            # If site is dynamic, it might have a message about enabling JavaScript. Check for that.
            if "enable javascript" in response.text.lower():
                print("Site is Dynamic. Switching to headless browser...")
                self.load_with_selenium()
            else:
                self.soup = BeautifulSoup(response.text, 'html.parser')

        except requests.RequestException:
            print("[+] Normal request failed. Trying Selenium...")
            self.load_with_selenium()

    def load_with_selenium(self):
        options = Options()
        options.add_argument("--headless")
        options.add_argument("--no-sandbox")
        options.add_argument("--disable-dev-shm-usage")

        service = Service(ChromeDriverManager().install())
        driver = webdriver.Chrome(service=service, options=options)
        driver.get(self.url)

        time.sleep(2)  # wait for JS to load

        html = driver.page_source
        self.soup = BeautifulSoup(html, 'html.parser')
        driver.quit()

    def extracting_the_title(self):
        tag = self.soup.find('title')
        return tag.get_text(strip=True) if tag else "No title"

    def parsing_the_body(self):
        body = self.soup.find('body')
        if not body:
            return "No body"

        for tag in body(["script", "style"]):
            tag.decompose()

        return ' '.join(body.get_text(separator=' ', strip=True).split())

    def collecting_all_pointing_urls(self, base):
        links = []
        for a in self.soup.find_all('a', href=True):
            full = urljoin(base, a['href'])
            if full.startswith(('http://', 'https://')):
                links.append(full)
        return links


def main():
    if len(sys.argv) != 2:
        print("Usage: python scraper.py <URL>")
        sys.exit(1)

    url = sys.argv[1].strip()

    if not url.startswith(("http://", "https://")):
        url = "https://" + url

    if "." not in url:
        print("Invalid URL format.")
        sys.exit(1)

    crawler = My_WebCrawler(url)

    print("=== TITLE ===")
    print(crawler.extracting_the_title())

    print("\n=== BODY ===")
    print(crawler.parsing_the_body())

    print("\n=== LINKS ===")
    links = crawler.collecting_all_pointing_urls(url)

    if not links:
        print("No links found.")
    else:
        for link in links:
            print(link)


if __name__ == "__main__":
    main()
