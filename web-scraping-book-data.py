import requests
from bs4 import BeautifulSoup
all_books=[]
for page in range(1,6):
    url=f"https://books.toscrape.com/catalogue/page-{page}.html"
    response=requests.get(url)
    response.encoding = "utf-8"
    soup=BeautifulSoup(response.text,"html.parser")
    books=soup.find_all(class_="product_pod")
    for book in books:
       name=book.find("h3").find("a")["title"]
       price=book.find(class_="price_color").text
       star=book.find(class_="star-rating")["class"][1]
       all_books.append({
         "书名":name,
         "价格":price,
         "评分":star
       })
import csv  
with open ("test.csv","w",newline="",encoding="utf-8") as f:
    writer=csv.writer(f)
    writer.writerow(["书名","价格","评分"])
    for book in all_books:
        writer.writerow([book["书名"],book["价格"],book["评分"]])       
