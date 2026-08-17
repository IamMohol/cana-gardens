from django.core.management.base import BaseCommand
from gardens_api.models import (
    SiteSetting,
    HeroSlide,
    Service,
    FeatureHighlight,
    Activity,
    GalleryItem,
    BlogPost,
)
import datetime


class Command(BaseCommand):
    help = 'Seed the database with authentic Cana Gardens data from WordPress site'

    def handle(self, *args, **kwargs):
        self.stdout.write("Seeding Cana Gardens data...")

        # Site Setting
        SiteSetting.objects.all().delete()
        SiteSetting.objects.create(
            site_name="Cana Gardens",
            tagline="The stunning countryside wedding venue you thought you would never find. Located only 10KM from Nairobi, the views are breathtaking and offer the perfect setting for you to tie the knot and celebrate all in one location!",
            phone_primary="+254 706 948 574",
            phone_secondary="+254 722 527 927",
            email="info@canagardens.co.ke",
            address="Off Kiambu Road, Nairobi, Kenya",
            opening_hours="Monday - Sunday: 8:00am - 7:00pm",
            consultation_hours="Grounds open for viewing anytime 7:00am - 6:00pm",
            facebook_url="https://www.facebook.com/Paradise-Gardens-704387486244600/",
            instagram_url="https://www.instagram.com/canagardens_ke/?hl=en",
            whatsapp_number="254706948574",
            video_url="https://canagardens.co.ke/wp-content/uploads/2022/01/Paradise-Garden.mp4",
            video_poster="https://canagardens.co.ke/wp-content/uploads/2022/01/Paradise-Gardens-scaled.jpg",
        )

        # Hero Slides
        HeroSlide.objects.all().delete()
        hero_images = [
            ("Lush Manicured Lawns", "https://canagardens.co.ke/wp-content/uploads/2022/01/Paradise-Gardens-view.jpeg"),
            ("Serene Countryside Scenery", "https://canagardens.co.ke/wp-content/uploads/2022/01/Paradise-Gardens-scaled.jpg"),
            ("Floating Deck & Water Feature", "https://canagardens.co.ke/wp-content/uploads/elementor/thumbs/Paradise-Gardens-weddings-events-scaled-pjlia5mw353fr3ks278c0zxa7ce40gqk5pbnwpvzew.jpg"),
            ("Corporate & Gala Setups", "https://canagardens.co.ke/wp-content/uploads/elementor/thumbs/Paradise-Gardens-corporate-events-scaled-pjli9mu4agdpawc33z3sn4o2bmyrqinxf49yb6nuvc.jpg"),
            ("Dream Wedding Ceremonies", "https://canagardens.co.ke/wp-content/uploads/elementor/thumbs/Paradise-Gardens-Photo-shoot-events-pjliln7vm8tlniw0z606i3k3kvrm3acgekdb2gurd4.jpg"),
        ]
        for idx, (title, img) in enumerate(hero_images):
            HeroSlide.objects.create(
                title=title,
                image_url=img,
                alt_text=f"Cana Gardens - {title}",
                order=idx,
                is_active=True,
            )

        # Services
        Service.objects.all().delete()
        services_data = [
            {
                "title": "Wedding",
                "slug": "wedding",
                "icon_name": "ring",
                "short_description": "Tie the knot surrounded by pristine landscape, rolling green lawns, and romantic water features.",
                "detailed_description": "Cana Gardens provides the ideal backdrop for both intimate and grand wedding ceremonies. With two dedicated lawns, couples can seamlessly transition from church or garden vows to an exquisite open-air reception.",
                "cover_image": "https://canagardens.co.ke/wp-content/uploads/elementor/thumbs/Paradise-Gardens-weddings-events-scaled-pjlia5mw353fr3ks278c0zxa7ce40gqk5pbnwpvzew.jpg",
                "order": 1,
            },
            {
                "title": "Photoshoot",
                "slug": "photo-shoot",
                "icon_name": "camera",
                "short_description": "Scenic photography backdrops including a floating deck, flowering pathways, and golden hour views.",
                "detailed_description": "Our well-maintained botanical grounds offer photographers and videographers versatile vantage points for bridal shoots, fashion sessions, music videos, and family portraits.",
                "cover_image": "https://canagardens.co.ke/wp-content/uploads/elementor/thumbs/Paradise-Gardens-Photo-shoot-events-pjliln7vm8tlniw0z606i3k3kvrm3acgekdb2gurd4.jpg",
                "order": 2,
            },
            {
                "title": "Corporate Events",
                "slug": "corporate-events",
                "icon_name": "users",
                "short_description": "Inspiring outdoor setting for team building, product launches, corporate galas, and year-end celebrations.",
                "detailed_description": "Escape boardroom monotony with open-air breakout zones, team building activity spaces, catering pavilions, and high-capacity secure parking for up to 400 vehicles.",
                "cover_image": "https://canagardens.co.ke/wp-content/uploads/elementor/thumbs/Paradise-Gardens-corporate-events-scaled-pjli9mu4agdpawc33z3sn4o2bmyrqinxf49yb6nuvc.jpg",
                "order": 3,
            },
            {
                "title": "Other Activities",
                "slug": "other-activities",
                "icon_name": "camera",
                "short_description": "Photoshoots, events and showers, picnics, birthdays, and relaxing family weekend retreats.",
                "detailed_description": "From friendly equestrian rides through countryside trails to catch-and-release fishing on the water body, Cana Gardens offers rejuvenating outdoor leisure for all ages.",
                "cover_image": "/img/photo_shoots.png",
                "order": 4,
            },
        ]
        for s in services_data:
            Service.objects.create(**s)

        # Feature Highlights
        FeatureHighlight.objects.all().delete()
        features_data = [
            {
                "title": "Convenient Location",
                "description": "Esteemed as one of the leading wedding venues in Kenya, there is no doubt that our most distinctive feature is our gardens. Set across 1 acre, enjoy a strong country feel while only 10KM from the City Center.",
                "icon_name": "city",
                "column_side": "left",
                "order": 1,
            },
            {
                "title": "Ample Parking",
                "description": "No need to worry about where your guests should park their vehicles. The grounds parking area can easily and securely accommodate 400 cars.",
                "icon_name": "car",
                "column_side": "left",
                "order": 2,
            },
            {
                "title": "Best of Both Worlds",
                "description": "Cana Gardens has two well-manicured lawns making it convenient for couples to easily host both the church ceremony and reception party all in one breathtaking venue.",
                "icon_name": "layers",
                "column_side": "right",
                "order": 1,
            },
            {
                "title": "Free Consultations",
                "description": "The grounds are open for viewing anytime from 7:00 AM to 6:00 PM every day. Karibu Cana Gardens to explore your dream event venue!",
                "icon_name": "calendar-check",
                "column_side": "right",
                "order": 2,
            },
        ]
        for f in features_data:
            FeatureHighlight.objects.create(**f)

        # Activities
        Activity.objects.all().delete()
        activities_data = [
            ("Photoshoots", "photo-shoots", "/img/photo_shoots.png", 1),
            ("Birthday Celebrations", "birthday-celebrations", "https://canagardens.co.ke/wp-content/uploads/elementor/thumbs/Paradise-gardens-birthday--pjhxk76lwcwmjqrb10wjphof2q8kidw03lum6uctjc.jpeg", 2),
            ("Picnic & Family Days", "picnic-family-days", "https://canagardens.co.ke/wp-content/uploads/elementor/thumbs/Paradise-Gardens-picnic-events1-pjli9zztlw89jvwkw0dzo61bx6tqltr6iseohrrvd4.jpeg", 3),
            ("Events & Showers", "events-showers", "/img/events_showers.png", 4),
        ]
        for title, slug, img, order in activities_data:
            Activity.objects.create(
                title=title,
                slug=slug,
                image_url=img,
                order=order,
                is_active=True,
            )

        # Blog Posts
        BlogPost.objects.all().delete()
        posts_data = [
            {
                "title": "Mother’s Day Celebration at Cana Gardens Nairobi",
                "slug": "mothers-day-celebration-at-paradise-gardens-nairobi",
                "cover_image": "https://canagardens.co.ke/wp-content/uploads/2026/05/WhatsApp-Image-2026-05-10-at-10.31.32-AM-768x1087.jpeg",
                "excerpt": "Mother’s Day is a time to slow down and appreciate the women who give so much to our families and communities. Celebrate in serene garden luxury.",
                "content": "Mother’s Day Celebration at Cana Gardens is designed to create unforgettable moments. Set against lush green landscapes, refreshing countryside breezes, and elegant garden seating, we offer tailor-made dining and picnic packages to honor mothers and matriarchs in an atmosphere of refined peace.",
                "category": "Events",
                "author": "Cana Gardens",
                "published_at": datetime.date(2026, 5, 10),
                "read_time": "2 min read",
                "is_published": True,
            },
            {
                "title": "Party Events at Cana Gardens",
                "slug": "party-events-at-paradise-gardens",
                "cover_image": "https://canagardens.co.ke/wp-content/uploads/2026/04/53e2d78e-1e7f-40ed-bab8-115dbf735a53-1-768x576.jpg",
                "excerpt": "Planning a party in Nairobi starts with one key decision: the venue. Discover why open manicured lawns elevate every milestone celebration.",
                "content": "From milestone anniversaries and lavish birthdays to graduation celebrations, hosting your party at Cana Gardens provides unmatched freedom. With ample 400-car secure parking, versatile catering zones, and sunset views, your guests will talk about the experience for years.",
                "category": "Music & Parties",
                "author": "Cana Gardens",
                "published_at": datetime.date(2026, 4, 9),
                "read_time": "3 min read",
                "is_published": True,
            },
            {
                "title": "Old School & Vibe Brunch: A Successful Easter Event at Cana Gardens",
                "slug": "old-school-vibe-brunch-nairobi-a-successful-easter-event-at-paradise-gardens",
                "cover_image": "https://canagardens.co.ke/wp-content/uploads/2026/04/867d0ffc-6028-4dde-816f-07b0aed8ff14-768x895.jpg",
                "excerpt": "A review of the Old School & Vibe Brunch Event. Easter brought great energy to Nairobi, and Cana Gardens was the destination of choice.",
                "content": "Our Easter Sunday Old School & Vibe Brunch welcomed hundreds of music lovers, families, and brunch enthusiasts. Guests enjoyed live DJ sets, handcrafted barbecues, cocktail lounges, and serene lakeside chillout zones across our manicured lawns.",
                "category": "Corporate & Music",
                "author": "Cana Gardens",
                "published_at": datetime.date(2026, 4, 8),
                "read_time": "4 min read",
                "is_published": True,
            },
        ]
        for p in posts_data:
            BlogPost.objects.create(**p)

        # Gallery items
        GalleryItem.objects.all().delete()
        gallery_data = [
            ("Cana Gardens Panorama View", "gardens", "https://canagardens.co.ke/wp-content/uploads/2022/01/Paradise-Gardens-view.jpeg", True, 1),
            ("Wedding Arch & Setup", "weddings", "https://canagardens.co.ke/wp-content/uploads/elementor/thumbs/Paradise-Gardens-weddings-events-scaled-pjlia5mw353fr3ks278c0zxa7ce40gqk5pbnwpvzew.jpg", True, 2),
            ("Lakeside Corporate Pavilion", "corporate", "https://canagardens.co.ke/wp-content/uploads/elementor/thumbs/Paradise-Gardens-corporate-events-scaled-pjli9mu4agdpawc33z3sn4o2bmyrqinxf49yb6nuvc.jpg", True, 3),
            ("Bridal Photoshoot on Lawn", "photoshoot", "https://canagardens.co.ke/wp-content/uploads/elementor/thumbs/Paradise-Gardens-Photo-shoot-events-pjliln7vm8tlniw0z606i3k3kvrm3acgekdb2gurd4.jpg", True, 4),
            ("Family Lawn Picnic", "picnics", "https://canagardens.co.ke/wp-content/uploads/elementor/thumbs/Paradise-Gardens-picnic-events1-pjli9zzuy4vptfsyz4skm1cin15wqa464xer124cg8.jpeg", True, 5),
            ("Lush Gardens for Photoshoots", "gardens", "/img/photo_shoots.png", False, 6),
            ("Sunset Reception Ambiance", "weddings", "https://canagardens.co.ke/wp-content/uploads/elementor/thumbs/Paradise-Gardens-weddings-events1-scaled-pjliaf19zhgaz774jbalpxjw573s5frvizuiphi1oo.jpeg", False, 7),
            ("Waterfront Event Deck", "gardens", "/img/events_showers.png", False, 8),
        ]
        for title, cat, img, featured, order in gallery_data:
            GalleryItem.objects.create(
                title=title,
                category=cat,
                image_url=img,
                caption=f"{title} at Cana Gardens Nairobi",
                is_featured=featured,
                order=order,
            )

        self.stdout.write(self.style.SUCCESS("Successfully seeded all Cana Gardens data!"))
