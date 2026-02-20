import requests
from bs4 import BeautifulSoup

response = requests.get("https://startcoding.pythonanywhere.com/basic")
html = response.text
soup = BeautifulSoup(html, 'html.parser')

category = soup.select_one(".product-category").text
name = soup.select_one(".product-name").text

# > 지정자 : 자식 태그를 찾아줌
link = soup.select_one(".product-name > a").attrs['href']

# 현재 이 태그 내에는 공백 문자열이 다수 포함되어 있음
# 문자열 양 끝에 있는 공백을 제거 해주는 함수 : strip()
price1 = soup.select_one(".product-price").text.strip()

# replace(변경 전 문자, 변경 후 문자) : 문자열 교체 함수
price2 = soup.select_one(".product-price").text.strip().replace(',', '').replace('원', '')

print(category, name, link, price1, price2)