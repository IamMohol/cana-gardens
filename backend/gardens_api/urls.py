from django.urls import path, include
from rest_framework.routers import DefaultRouter

from .views import (
    SiteSettingViewSet,
    HeroSlideViewSet,
    ServiceViewSet,
    FeatureHighlightViewSet,
    ActivityViewSet,
    GalleryItemViewSet,
    BlogPostViewSet,
    InquiryViewSet,
    HomePageDataAPIView,
)

router = DefaultRouter()
router.register(r'site-settings', SiteSettingViewSet, basename='site-settings')
router.register(r'hero-slides', HeroSlideViewSet, basename='hero-slides')
router.register(r'services', ServiceViewSet, basename='services')
router.register(r'features', FeatureHighlightViewSet, basename='features')
router.register(r'activities', ActivityViewSet, basename='activities')
router.register(r'gallery', GalleryItemViewSet, basename='gallery')
router.register(r'blog', BlogPostViewSet, basename='blog')
router.register(r'inquiries', InquiryViewSet, basename='inquiries')

urlpatterns = [
    path('home-data/', HomePageDataAPIView.as_view(), name='home-data'),
    path('', include(router.urls)),
]
