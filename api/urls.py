from django.urls import path, include
from rest_framework.routers import DefaultRouter
from .views import NewsArticleViewSet, KeywordViewSet, NewsSourceViewSet, UserPreferenceViewSet

router = DefaultRouter()
router.register('news', NewsArticleViewSet)
router.register('keywords', KeywordViewSet)
router.register('sources', NewsSourceViewSet)
router.register('preferences', UserPreferenceViewSet)

urlpatterns = [
    path('', include(router.urls)),
]
