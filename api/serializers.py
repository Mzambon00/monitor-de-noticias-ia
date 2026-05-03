from rest_framework import serializers
from news.models import NewsArticle, Keyword, NewsSource, UserPreference

class NewsArticleSerializer(serializers.ModelSerializer):
    source_name = serializers.CharField(source='source.name', read_only=True)
    
    class Meta:
        model = NewsArticle
        fields = ['id', 'title', 'summary', 'url', 'image_url', 'source_name', 
                  'published_at', 'viewed_count', 'relevance_score']

class KeywordSerializer(serializers.ModelSerializer):
    class Meta:
        model = Keyword
        fields = ['id', 'name', 'description', 'is_active']

class NewsSourceSerializer(serializers.ModelSerializer):
    class Meta:
        model = NewsSource
        fields = ['id', 'name', 'url', 'source_type', 'is_active', 'priority']

class UserPreferenceSerializer(serializers.ModelSerializer):
    class Meta:
        model = UserPreference
        fields = ['id', 'keywords', 'sources', 'email_digest', 'push_notifications']
