from django.db import models
from django.utils.text import slugify


class SiteSetting(models.Model):
    site_name = models.CharField(max_length=150, default="Cana Gardens")
    tagline = models.CharField(
        max_length=255,
        default="The stunning countryside wedding venue you thought you would never find.",
    )
    phone_primary = models.CharField(max_length=50, default="+254 706 948 574")
    phone_secondary = models.CharField(max_length=50, default="+254 722 527 927")
    email = models.EmailField(default="info@canagardens.co.ke")
    address = models.CharField(max_length=255, default="Off Kiambu Road, Nairobi, Kenya")
    opening_hours = models.CharField(max_length=150, default="Monday - Sunday: 8:00am - 7:00pm")
    consultation_hours = models.CharField(max_length=150, default="Grounds open for viewing 7:00am - 6:00pm")
    facebook_url = models.URLField(
        default="https://www.facebook.com/Paradise-Gardens-704387486244600/",
        blank=True,
    )
    instagram_url = models.URLField(
        default="https://www.instagram.com/canagardens_ke/?hl=en",
        blank=True,
    )
    whatsapp_number = models.CharField(max_length=30, default="254706948574")
    video_url = models.URLField(
        default="https://canagardens.co.ke/wp-content/uploads/2022/01/Paradise-Garden.mp4",
        blank=True,
    )
    video_poster = models.URLField(
        default="https://canagardens.co.ke/wp-content/uploads/2022/01/Paradise-Gardens-scaled.jpg",
        blank=True,
    )

    class Meta:
        verbose_name = "Site Setting"
        verbose_name_plural = "Site Settings"

    def __str__(self):
        return self.site_name


class HeroSlide(models.Model):
    title = models.CharField(max_length=150, blank=True)
    image_url = models.URLField()
    alt_text = models.CharField(max_length=200, default="Cana Gardens")
    order = models.PositiveIntegerField(default=0)
    is_active = models.BooleanField(default=True)

    class Meta:
        ordering = ['order', 'id']

    def __str__(self):
        return self.title or f"Slide {self.id}"


class Service(models.Model):
    title = models.CharField(max_length=150)
    slug = models.SlugField(unique=True, blank=True)
    icon_name = models.CharField(
        max_length=50,
        help_text="Icon identifier e.g. ring, camera, users, tree",
        default="ring"
    )
    short_description = models.TextField(blank=True)
    detailed_description = models.TextField(blank=True)
    cover_image = models.URLField(blank=True)
    featured = models.BooleanField(default=True)
    order = models.PositiveIntegerField(default=0)

    class Meta:
        ordering = ['order', 'id']

    def save(self, *args, **kwargs):
        if not self.slug:
            self.slug = slugify(self.title)
        super().save(*args, **kwargs)

    def __str__(self):
        return self.title


class FeatureHighlight(models.Model):
    SIDE_CHOICES = [
        ('left', 'Left Column'),
        ('right', 'Right Column'),
    ]
    title = models.CharField(max_length=150)
    description = models.TextField()
    icon_name = models.CharField(max_length=50, default="city")
    column_side = models.CharField(max_length=10, choices=SIDE_CHOICES, default='left')
    order = models.PositiveIntegerField(default=0)

    class Meta:
        ordering = ['column_side', 'order', 'id']

    def __str__(self):
        return f"{self.title} ({self.column_side})"


class Activity(models.Model):
    title = models.CharField(max_length=150)
    slug = models.SlugField(unique=True, blank=True)
    image_url = models.URLField()
    order = models.PositiveIntegerField(default=0)
    is_active = models.BooleanField(default=True)

    class Meta:
        verbose_name_plural = "Activities"
        ordering = ['order', 'id']

    def save(self, *args, **kwargs):
        if not self.slug:
            self.slug = slugify(self.title)
        super().save(*args, **kwargs)

    def __str__(self):
        return self.title


class GalleryItem(models.Model):
    CATEGORY_CHOICES = [
        ('all', 'All'),
        ('weddings', 'Weddings'),
        ('corporate', 'Corporate Events'),
        ('picnics', 'Picnics & Parties'),
        ('photoshoot', 'Photoshoots'),
        ('gardens', 'Gardens & Scenery'),
    ]
    title = models.CharField(max_length=150)
    category = models.CharField(max_length=30, choices=CATEGORY_CHOICES, default='weddings')
    image_url = models.URLField()
    caption = models.CharField(max_length=255, blank=True)
    is_featured = models.BooleanField(default=False)
    order = models.PositiveIntegerField(default=0)

    class Meta:
        ordering = ['order', '-id']

    def __str__(self):
        return f"{self.title} - {self.get_category_display()}"


class BlogPost(models.Model):
    title = models.CharField(max_length=255)
    slug = models.SlugField(unique=True, blank=True)
    cover_image = models.URLField()
    excerpt = models.TextField()
    content = models.TextField()
    category = models.CharField(max_length=100, default="Events")
    author = models.CharField(max_length=100, default="Cana Gardens")
    published_at = models.DateField()
    read_time = models.CharField(max_length=50, default="3 min read")
    is_published = models.BooleanField(default=True)

    class Meta:
        ordering = ['-published_at', '-id']

    def save(self, *args, **kwargs):
        if not self.slug:
            self.slug = slugify(self.title)
        super().save(*args, **kwargs)

    def __str__(self):
        return self.title


class Inquiry(models.Model):
    EVENT_CHOICES = [
        ('wedding', 'Wedding Ceremony & Reception'),
        ('photoshoot', 'Photo Shoot'),
        ('corporate', 'Corporate Event'),
        ('party', 'Birthday / Picnic / Party'),
        ('photo_shoots', 'Photoshoots'),
        ('events_showers', 'Events & Showers'),
        ('other', 'Other Activities'),
    ]
    STATUS_CHOICES = [
        ('new', 'New'),
        ('contacted', 'Contacted'),
        ('booked', 'Booked / Confirmed'),
        ('closed', 'Closed'),
    ]
    name = models.CharField(max_length=150)
    phone = models.CharField(max_length=50)
    email = models.EmailField(blank=True)
    event_type = models.CharField(max_length=50, choices=EVENT_CHOICES, default='wedding')
    estimated_guests = models.PositiveIntegerField(null=True, blank=True)
    event_date = models.DateField(null=True, blank=True)
    message = models.TextField()
    status = models.CharField(max_length=20, choices=STATUS_CHOICES, default='new')
    created_at = models.DateTimeField(auto_now_add=True)

    class Meta:
        verbose_name_plural = "Inquiries"
        ordering = ['-created_at']

    def __str__(self):
        return f"{self.name} - {self.get_event_type_display()} ({self.created_at.strftime('%Y-%m-%d')})"
