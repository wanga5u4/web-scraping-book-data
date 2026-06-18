import requests
from bs4 import BeautifulSoup
import pandas as pd
all_books=[]
for page in range(1,6):
    url=f"https://books.toscrape.com/catalogue/page-{page}.html"
    response=requests.get(url)
    response.encoding = "utf-8"
    soup=BeautifulSoup(response.text,"html.parser")
    books=soup.find_all(class_="product_pod")
    for book in books:
       name=book.find("h3").find("a")["title"]
       price=float(book.find(class_="price_color").text.replace("£",""))
       star=book.find(class_="star-rating")["class"][1]
       all_books.append({
         "书名":name,
         "价格":price,
         "评分":star
       })
df = pd.DataFrame(all_books)
while True:
    print("\n===== 图书查询系统 =====")
    print("1. 查看五星图书")
    print("2. 搜索书名")
    print("3. 评分统计")
    print("4. 最贵的10本书")
    print("5. 退出")
    choice = input("请选择功能：")
    if choice == "1":
        print("\n五星图书:")
        print(df[df["评分"] == "Five"]["书名"])
    elif choice == "2":
        keyword = input("请输入书名关键词：")
        print("\n搜索结果:")
        result = df[df["书名"].str.contains(keyword,case=False)]
        if result.empty:
            print("未找到相关书籍。")
        print(result)
    elif choice == "3":
        print("\n评分统计:")
        print(df["评分"].value_counts())
    elif choice == "4":
        print("\n最贵的10本书:")
        print(df.sort_values(by="价格", ascending=False).head(10)[["书名", "价格"]])
    elif choice == "5":
        print("退出系统。")
        break
    else:
        print("无效选择，请重新输入。")


