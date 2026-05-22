import requests
import bs4

KEYWORDS = ['дизайн', 'фото', 'web', 'python']

url = 'https://habr.com/ru/articles/'
response = requests.get(url)

soup= bs4.BeautifulSoup(response.text, 'lxml')
articles_list = soup.select_one('div.tm-page')
articles = articles_list.select('article.tm-articles-list__item')

for article in articles:
    title_tag = article.select_one('h2.tm-title')
    title = title_tag.text.strip()

    full_link = 'https://habr.com' + title_tag.select_one('a')['href']

    time_tag = article.select_one('time')
    date = time_tag['title']

    preview = article.text.lower()

    for keyword in KEYWORDS:

        if keyword.lower() in preview:
            print(f'{date} – {title} – {full_link}')

            break



