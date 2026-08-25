import requests
from bs4 import BeautifulSoup

url = "https://example.com"

response = requests.get(url)

soup = BeautifulSoup(response.content, "html5lib")

print(soup.title.text)

for heading in soup.find_all("h1"):
 print(heading.text)
