from celery import shared_task
from datetime import datetime
from .scrapers import NewsScraper
from news.models import NewsSource

@shared_task
def scrape_all_sources():
    scraper = NewsScraper()
    sources = NewsSource.objects.filter(is_active=True)
    results = {}
    
    for source in sources:
        try:
            count = scraper.scrape_source(source)
            results[source.name] = count
        except Exception as e:
            results[source.name] = f'Error: {e}'
    
    return results

@shared_task
def scrape_single_source(source_id):
    scraper = NewsScraper()
    source = NewsSource.objects.get(id=source_id)
    count = scraper.scrape_source(source)
    return {source.name: count}
