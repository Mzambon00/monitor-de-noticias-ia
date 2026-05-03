from django.db import models
from django.contrib.auth.models import User

class Keyword(models.Model):
    name = models.CharField(max_length=100, unique=True)
    description = models.TextField(blank=True, null=True)
    is_active = models.BooleanField(default=True)
    created_by = models.ForeignKey(User, on_delete=models.SET_NULL, null=True, blank=True)
    created_at = models.DateTimeField(auto_now_add=True)
    
    def __str__(self):
        return self.name

class NewsSource(models.Model):
    SOURCE_TYPES = [
        ('rss', 'RSS Feed'),
        ('html', 'HTML Scraping'),
        ('api', 'API'),
    ]
    
    name = models.CharField(max_length=100)
    url = models.URLField()
    source_type = models.CharField(max_length=10, choices=SOURCE_TYPES, default='rss')
    is_active = models.BooleanField(default=True)
    priority = models.IntegerField(default=1)
    last_scraped = models.DateTimeField(null=True, blank=True)
    created_at = models.DateTimeField(auto_now_add=True)
    
    def __str__(self):
        return self.name

class NewsArticle(models.Model):
    title = models.CharField(max_length=500)
    summary = models.TextField()
    content = models.TextField(blank=True, null=True)
    url = models.URLField(unique=True)
    image_url = models.URLField(blank=True, null=True)
    source = models.ForeignKey(NewsSource, on_delete=models.CASCADE)
    keywords = models.ManyToManyField(Keyword, blank=True)
    published_at = models.DateTimeField()
    scraped_at = models.DateTimeField(auto_now_add=True)
    viewed_count = models.IntegerField(default=0)
    shared_count = models.IntegerField(default=0)
    relevance_score = models.FloatField(default=0.0)
    
    def __str__(self):
        return self.title[:100]

class UserPreference(models.Model):
    user = models.OneToOneField(User, on_delete=models.CASCADE)
    keywords = models.ManyToManyField(Keyword, blank=True)
    sources = models.ManyToManyField(NewsSource, blank=True)
    email_digest = models.BooleanField(default=True)
    push_notifications = models.BooleanField(default=True)
    created_at = models.DateTimeField(auto_now_add=True)
    
    def __str__(self):
        return f"{self.user.username} Preferences"
