import requests
from bs4 import BeautifulSoup
import pandas as pd

# Website URL
url = "https://quotes.toscrape.com"

# Send request
response = requests.get(url)

# Parse HTML
soup = BeautifulSoup(response.text, "html.parser")

# Find all quote blocks
quotes = soup.find_all("div", class_="quote")

# Empty lists
quote_list = []
author_list = []

# Extract data
for quote in quotes:
    text = quote.find("span", class_="text").text
    author = quote.find("small", class_="author").text

    quote_list.append(text)
    author_list.append(author)

# Create DataFrame
df = pd.DataFrame({
    "Quote": quote_list,
    "Author": author_list
})

# Display data
print(df)

# Save CSV
df.to_csv("Quotes_Dataset.csv", index=False)

print("Dataset saved successfully!")