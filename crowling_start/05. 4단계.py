import requests
from bs4 import BeautifulSoup
import pandas as pd

# 2차원 배열 형태로 데이터 저장
data = []
for i in range(1, 5):
    response = requests.get(f"https://startcoding.pythonanywhere.com/basic?page={i}")
    html = response.text
    soup = BeautifulSoup(html, 'html.parser')

    items = soup.select(".product")

    for item in items:
        category = item.select_one(".product-category").text
        name = item.select_one(".product-name").text
        link = item.select_one(".product-name > a").attrs['href']
        price = item.select_one(".product-price").text.split('원')[0].replace(',', '')
        data.append([category, name, link, price])
        print(category, name, link, price)

# 데이터 프레임 만들기
df = pd.DataFrame(data, columns=['카테고리', '상품명', '상세페이지링크', '가격'])

# 엑셀 저장(index값 자동 생성)
df.to_excel('result.xlsx')

# index값 없이
# df.to_excel('result.xlsx' index=False)