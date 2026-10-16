import os
from datetime import date
apikey = os.getenv("NEWSAPIKEY")
articles = []
def getTechNews():
    import requests
    if not apikey:
        raise ValueError('NEWSAPIKEY is required for an explicit news request')
    articles = []
    Todaydate = str(date.today())
    url = f"https://newsapi.org/v2/top-headlines?country=us&category=business&from={Todaydate}&sortBy=popularity&apiKey=" + apikey
    response = requests.get(url, timeout=20)
    response.raise_for_status()
    data = response.json()
    i=0
    for article in data['articles']:
        if i == 30:
            break
        articles.append(article['title'])
        i += 1
    return articles

def getArticles():
    return getTechNews()

