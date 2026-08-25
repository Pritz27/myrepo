import requests
from bs4 import BeautifulSoup
from urllib.parse import urljoin

url = "https://sample-files.com/documents/pdf/"

headers = {
    "User-Agent": "Mozilla/5.0"
}

response = requests.get(url, headers=headers, timeout=20)

print("Website status:", response.status_code)

soup = BeautifulSoup(response.text, "html.parser")

pdf_link = None

for link in soup.find_all("a", href=True):
    href = link["href"]

    if ".pdf" in href.lower():
        pdf_link = urljoin(url, href)
        break

if pdf_link:
    print("Found PDF:")
    print(pdf_link)

    pdf_response = requests.get(
        pdf_link,
        headers=headers,
        timeout=30
    )

    print("PDF status:", pdf_response.status_code)

    if pdf_response.status_code == 200:
        with open("downloaded.pdf", "wb") as file:
            file.write(pdf_response.content)

        print("PDF downloaded successfully!")
        print("Saved as: downloaded.pdf")
    else:
        print("Could not download the PDF.")

else:
    print("No PDF link found.")
