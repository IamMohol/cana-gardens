from django.contrib import admin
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


@admin.register(SiteSetting)
class SiteSettingAdmin(admin.ModelAdmin):
    list_display = ('site_name', 'phone_primary', 'email', 'address')


@admin.register(HeroSlide)
class HeroSlideAdmin(admin.ModelAdmin):
    list_display = ('id', 'title', 'order', 'is_active')
    list_editable = ('order', 'is_active')
    search_fields = ('title', 'alt_text')


@admin.register(Service)
class ServiceAdmin(admin.ModelAdmin):
    list_display = ('title', 'icon_name', 'featured', 'order')
    list_editable = ('order', 'featured')
    prepopulated_fields = {'slug': ('title',)}
    search_fields = ('title', 'short_description')


@admin.register(FeatureHighlight)
class FeatureHighlightAdmin(admin.ModelAdmin):
    list_display = ('title', 'column_side', 'icon_name', 'order')
    list_filter = ('column_side',)
    list_editable = ('order',)
    search_fields = ('title', 'description')


@admin.register(Activity)
class ActivityAdmin(admin.ModelAdmin):
    list_display = ('title', 'order', 'is_active')
    list_editable = ('order', 'is_active')
    prepopulated_fields = {'slug': ('title',)}


@admin.register(GalleryItem)
class GalleryItemAdmin(admin.ModelAdmin):
    list_display = ('title', 'category', 'is_featured', 'order')
    list_filter = ('category', 'is_featured')
    list_editable = ('order', 'is_featured')
    search_fields = ('title', 'caption')


@admin.register(BlogPost)
class BlogPostAdmin(admin.ModelAdmin):
    list_display = ('title', 'category', 'published_at', 'is_published')
    list_filter = ('category', 'is_published', 'published_at')
    list_editable = ('is_published',)
    prepopulated_fields = {'slug': ('title',)}
    search_fields = ('title', 'excerpt', 'content')


@admin.register(Inquiry)
class InquiryAdmin(admin.ModelAdmin):
    list_display = ('name', 'phone', 'email', 'event_type', 'event_date', 'status', 'created_at')
    list_filter = ('status', 'event_type', 'created_at')
    list_editable = ('status',)
    search_fields = ('name', 'phone', 'email', 'message')
    readonly_fields = ('created_at',)
