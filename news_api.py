import requests

query = "artificial intelligence"
api = "e71a59014aa841b4a31b896cc1a0b925"

url = f"https://newsapi.org/v2/everything?q={query}&from=2026-05-26&sortBy=publishedAt&apiKey={api}"
print(url)
r = requests.get(url)
data = r.json()
articles = data["articles"]

for index, article in enumerate(articles):
    print( index+1, article["title"], article["url"])
    print("\n***************************************\n")