import requests
from bs4 import BeautifulSoup

response = requests.get("https://startcoding.pythonanywhere.com/basic")
html = response.text
soup = BeautifulSoup(html, 'html.parser')

# 요소 전부 다 들고 오기
print(soup.select_one(".brand-name"))

# 텍스트만 추출
print(soup.select_one(".brand-name").text)

# 키, 밸류의 형태로 추출
print(soup.select_one(".brand-name").attrs)

# 가지고 오고 싶은 속성값을 뒤여 붙여서 해당 값만 추출
print(soup.select_one(".brand-name").attrs['href'])