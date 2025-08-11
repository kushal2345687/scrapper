# python -m pip install requests
# get data from web (html, json, xml)
# python -m pip install beautifulsoup4
# parse html


import requests
from bs4 import BeautifulSoup

# url of the website to scrape
url = "http://books.toscrape.com/"

def scrape_books(url):
    response = requests.get(url)
    if response.status_code != 200:
        return []
    
    #set encoding explicitly to handle special characaters correctl
    response.encoding = response.apparent_encoding
    
    all_books = []

    
    soup =  BeautifulSoup(response.text, "html.parser")
    books = soup.find_all('article', class_='product_pod')
    
    for book in books:
        title = book.h3.a['title']
        price_text = book.find('p', class_='price_color').text
        currency = price_text[0]   # e.g. '£'
        price = float(price_text[1:])  # Convert to float
        all_books.append({
            "title": title,
            "currency": currency,
            "price": price,
        })
       
    return all_books
    
books = scrape_books(url)



   
    
with open("books.csv", "w", newline="", encoding="utf-8") as f:
    import csv
    
    
    writer = csv.DictWriter(f, fieldnames = ["title", "currency", "price"])
    writer.writeheader ()
    writer.writerows(books)
with open("books.json", "w", encoding= "utf-8") as f:    
     import json
     json.dump(books, f, indent=4, ensure_ascii = False)

