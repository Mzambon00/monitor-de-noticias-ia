import requests
from bs4 import BeautifulSoup
import feedparser
from datetime import datetime
from news.models import NewsArticle

class BaseScraper:
    def __init__(self, source):
        self.source = source
        self.headers = {
            'User-Agent': 'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36'
        }

class FeedScraper(BaseScraper):
    def scrape(self):
        articles = []
        try:
            feed = feedparser.parse(self.source.url)
            for entry in feed.entries[:20]:
                article_data = {
                    'title': entry.get('title', ''),
                    'url': entry.get('link', ''),
                    'summary': entry.get('summary', '')[:500],
                    'published_at': datetime.now(),
                    'source': self.source,
                }
                articles.append(article_data)
        except Exception as e:
            print(f"Erro no RSS {self.source.url}: {e}")
        return articles

class HTMLScraper(BaseScraper):
    def scrape(self):
        articles = []
        try:
            response = requests.get(self.source.url, headers=self.headers, timeout=30)
            soup = BeautifulSoup(response.content, 'html.parser')
            
            # Procurar elementos comuns de notícias
            for item in soup.find_all('a', href=True):
                title = item.get_text(strip=True)
                link = item['href']
                
                if title and len(title) > 20 and 'http' in link:
                    articles.append({
                        'title': title[:200],
                        'url': link if link.startswith('http') else f"{self.source.url.rstrip('/')}{link}",
                        'summary': title[:300],
                        'published_at': datetime.now(),
                        'source': self.source,
                    })
            
            # Remover duplicatas
            unique = []
            seen = set()
            for a in articles:
                if a['url'] not in seen:
                    seen.add(a['url'])
                    unique.append(a)
            
            return unique[:15]
        except Exception as e:
            print(f"Erro no HTML {self.source.url}: {e}")
        return []

class NewsScraper:
    def __init__(self):
        self.scrapers = {
            'rss': FeedScraper,
            'html': HTMLScraper,
            'api': HTMLScraper,
        }
    
    def scrape_source(self, source):
        scraper_class = self.scrapers.get(source.source_type)
        if not scraper_class:
            return 0
        
        scraper = scraper_class(source)
        articles = scraper.scrape()
        
        created_count = 0
        for article_data in articles:
            obj, created = NewsArticle.objects.get_or_create(
                url=article_data['url'],
                defaults=article_data
            )
            if created:
                created_count += 1
        
        source.last_scraped = datetime.now()
        source.save()
        return created_count
