from rest_framework import viewsets, status
from rest_framework.decorators import api_view
from rest_framework.response import Response
from rest_framework.views import APIView

from .models import (
    SiteSetting,
    HeroSlide,
    Service,
    FeatureHighlight,
    Activity,
    GalleryItem,
    BlogPost,
    Inquiry,
)
from .serializers import (
    SiteSettingSerializer,
    HeroSlideSerializer,
    ServiceSerializer,
    FeatureHighlightSerializer,
    ActivitySerializer,
    GalleryItemSerializer,
    BlogPostSerializer,
    InquirySerializer,
)


class SiteSettingViewSet(viewsets.ReadOnlyModelViewSet):
    queryset = SiteSetting.objects.all()
    serializer_class = SiteSettingSerializer

    def list(self, request, *args, **kwargs):
        setting = SiteSetting.objects.first()
        if not setting:
            setting = SiteSetting.objects.create()
        serializer = self.get_serializer(setting)
        return Response(serializer.data)


class HeroSlideViewSet(viewsets.ReadOnlyModelViewSet):
    queryset = HeroSlide.objects.filter(is_active=True).order_by('order', 'id')
    serializer_class = HeroSlideSerializer


class ServiceViewSet(viewsets.ReadOnlyModelViewSet):
    queryset = Service.objects.all().order_by('order', 'id')
    serializer_class = ServiceSerializer
    lookup_field = 'slug'


class FeatureHighlightViewSet(viewsets.ReadOnlyModelViewSet):
    queryset = FeatureHighlight.objects.all().order_by('column_side', 'order', 'id')
    serializer_class = FeatureHighlightSerializer


class ActivityViewSet(viewsets.ReadOnlyModelViewSet):
    queryset = Activity.objects.filter(is_active=True).order_by('order', 'id')
    serializer_class = ActivitySerializer


class GalleryItemViewSet(viewsets.ReadOnlyModelViewSet):
    serializer_class = GalleryItemSerializer

    def get_queryset(self):
        queryset = GalleryItem.objects.all().order_by('order', '-id')
        category = self.request.query_params.get('category')
        if category and category != 'all':
            queryset = queryset.filter(category=category)
        return queryset


class BlogPostViewSet(viewsets.ReadOnlyModelViewSet):
    serializer_class = BlogPostSerializer
    lookup_field = 'slug'

    def get_queryset(self):
        queryset = BlogPost.objects.filter(is_published=True).order_by('-published_at', '-id')
        limit = self.request.query_params.get('limit')
        if limit and limit.isdigit():
            queryset = queryset[:int(limit)]
        return queryset


class InquiryViewSet(viewsets.ModelViewSet):
    queryset = Inquiry.objects.all().order_by('-created_at')
    serializer_class = InquirySerializer
    http_method_names = ['get', 'post', 'head', 'options']

    def create(self, request, *args, **kwargs):
        serializer = self.get_serializer(data=request.data)
        serializer.is_valid(raise_exception=True)
        inquiry = serializer.save()
        
        return Response(
            {
                "success": True,
                "message": "Thank you for reaching out to Cana Gardens! We have received your inquiry and our team will get in touch shortly.",
                "data": serializer.data,
            },
            status=status.HTTP_201_CREATED,
        )


class HomePageDataAPIView(APIView):
    """
    Combined endpoint for lightning-fast Nuxt SSR homepage rendering in a single network round-trip.
    """
    def get(self, request):
        setting = SiteSetting.objects.first()
        if not setting:
            setting = SiteSetting.objects.create()

        hero_slides = HeroSlide.objects.filter(is_active=True).order_by('order', 'id')
        services = Service.objects.all().order_by('order', 'id')
        features = FeatureHighlight.objects.all().order_by('column_side', 'order', 'id')
        activities = Activity.objects.filter(is_active=True).order_by('order', 'id')
        latest_posts = BlogPost.objects.filter(is_published=True).order_by('-published_at', '-id')[:3]

        return Response({
            "site_setting": SiteSettingSerializer(setting).data,
            "hero_slides": HeroSlideSerializer(hero_slides, many=True).data,
            "services": ServiceSerializer(services, many=True).data,
            "features_left": FeatureHighlightSerializer(features.filter(column_side='left'), many=True).data,
            "features_right": FeatureHighlightSerializer(features.filter(column_side='right'), many=True).data,
            "activities": ActivitySerializer(activities, many=True).data,
            "latest_posts": BlogPostSerializer(latest_posts, many=True).data,
        })
