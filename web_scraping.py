import requests
from bs4 import BeautifulSoup
import pandas as pd

url = "https://quotes.toscrape.com/"
response = requests.get(url)

# ✅ Optional: Save raw HTML for reference
with open("data/raw_page.html", "w", encoding="utf-8") as f:
    f.write(response.text)

# Parse HTML
soup = BeautifulSoup(response.text, "html.parser")

quotes_data = []

quotes = soup.find_all("div", class_="quote")

for quote in quotes:
    text = quote.find("span", class_="text").text
    author = quote.find("small", class_="author").text
    tags = [tag.text for tag in quote.find_all("a", class_="tag")]

    quotes_data.append({
        "Quote": text,
        "Author": author,
        "Tags": ", ".join(tags)
    })

df = pd.DataFrame(quotes_data)
df.to_csv("data/quotes.csv", index=False)

print("Web scraping completed. Data saved to data/quotes.csv")
