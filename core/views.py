import json
from django.shortcuts import render
from django.http import JsonResponse, HttpResponse
from django.core.mail import send_mail
from django.conf import settings


FEATURED_PROJECTS = [
    {
        "slug": "gyara",
        "title": "Gyara — Artisan Marketplace",
        "overline": "Full-Stack Web + Mobile Ecosystem",
        "category": "fullstack",
        "category_label": "Web & Mobile",
        "year": "2026",
        "summary": (
            "An end-to-end on-demand artisan marketplace connecting homeowners with verified electricians, "
            "plumbers, and technicians. Features a Django REST & Channels backend, customer/artisan Flutter apps, "
            "live job dispatch, Agora calls, Paystack split payments, and real-time tracking."
        ),
        "highlights": ["Web Portal + Flutter Customer & Artisan Apps", "Paystack Split Payments & Live Tracking"],
        "tech": ["Django", "Flutter", "Riverpod", "PostgreSQL", "Firebase", "WebSockets"],
        "image_url": "https://res.cloudinary.com/dormpccho/image/upload/v1798645028/portfolio_showcase/zug_website_img.png",
        "video_mp4": "https://res.cloudinary.com/dormpccho/video/upload/f_mp4,q_auto/v1798645035/portfolio_showcase/zug_website_vid.mp4",
        "video_url": "https://res.cloudinary.com/dormpccho/video/upload/v1798645035/portfolio_showcase/zug_website_vid.webm",
        "app_media": {
            "label": "Flutter App",
            "image_url": "https://res.cloudinary.com/dormpccho/video/upload/so_2/v1798659785/portfolio_showcase/zug_app_vid.jpg",
            "video_mp4": "https://res.cloudinary.com/dormpccho/video/upload/f_mp4,q_auto/v1798659785/portfolio_showcase/zug_app_vid.mp4",
            "video_url": "https://res.cloudinary.com/dormpccho/video/upload/v1798659785/portfolio_showcase/zug_app_vid.mp4",
        },
        "live_url": "",
    },
    {
        "slug": "bejaski-handyman",
        "title": "Bejaski Handyman",
        "overline": "On-Demand Home Services Platform",
        "category": "fullstack",
        "category_label": "Web & Mobile",
        "year": "2026",
        "summary": (
            "A complete home and office service booking ecosystem with transparent pricing, instant technician matching, "
            "property management, and dedicated Flutter mobile apps for customers and workers powered by a unified Django API."
        ),
        "highlights": ["iOS/Android Customer & Worker Apps", "Instant Dispatch & Booking Scheduler"],
        "tech": ["Django", "Flutter", "PostgreSQL", "REST API", "WebSockets"],
        "image_url": "https://res.cloudinary.com/dormpccho/image/upload/v1798645036/portfolio_showcase/handyman_website_img.png",
        "video_mp4": "https://res.cloudinary.com/dormpccho/video/upload/f_mp4,q_auto/v1798645040/portfolio_showcase/handyman_website_vid.mp4",
        "video_url": "https://res.cloudinary.com/dormpccho/video/upload/v1798645040/portfolio_showcase/handyman_website_vid.webm",
        "app_media": {
            "label": "Flutter App",
            "image_url": "https://res.cloudinary.com/dormpccho/image/upload/v1798645074/portfolio_showcase/handyman_app_img.png",
            "video_mp4": "https://res.cloudinary.com/dormpccho/video/upload/f_mp4,q_auto/v1798645076/portfolio_showcase/handyman_app_vid.mp4",
            "video_url": "https://res.cloudinary.com/dormpccho/video/upload/v1798645076/portfolio_showcase/handyman_app_vid.mov",
        },
        "live_url": "https://bejaskihandyman.com/",
    },
    {
        "slug": "chop-central",
        "title": "Chop Central",
        "overline": "Food Pre-Order & Wallet Commerce",
        "category": "commerce",
        "category_label": "Commerce & Hospitality",
        "year": "2026",
        "summary": (
            "An authentic Nigerian meal pre-order and gifting platform with a built-in feeding wallet, "
            "scheduled weekend menu drops with production limits, category filtering, and a custom kitchen manager dashboard."
        ),
        "highlights": ["Feeding Wallet & Meal Gifting", "Weekly Drop Scheduling & Kitchen Admin"],
        "tech": ["Django", "Python", "SQLite/Postgres", "Custom CSS", "JavaScript"],
        "image_url": "https://res.cloudinary.com/dormpccho/image/upload/v1798645042/portfolio_showcase/chopcentral_img.png",
        "video_mp4": "https://res.cloudinary.com/dormpccho/video/upload/f_mp4,q_auto/v1798645045/portfolio_showcase/chopcentral_vid.mp4",
        "video_url": "https://res.cloudinary.com/dormpccho/video/upload/v1798645045/portfolio_showcase/chopcentral_vid.webm",
        "app_media": None,
        "live_url": "",
    },
    {
        "slug": "nwanyioma-hotel",
        "title": "Nwanyioma Hotel",
        "overline": "Multi-Branch Hospitality System",
        "category": "commerce",
        "category_label": "Commerce & Hospitality",
        "year": "2026",
        "summary": (
            "A direct hotel reservation and property management platform spanning two live branches (Ebocha & Okwuzi). "
            "Includes instant room availability search, branch switching, dining & 24/7 room service booking, and staff dashboard."
        ),
        "highlights": ["Live Branch Switching & Availability", "Direct Room & Dining Reservations"],
        "tech": ["Django", "Cloudinary", "PostgreSQL", "Responsive UI"],
        "image_url": "https://res.cloudinary.com/dormpccho/image/upload/v1798645052/portfolio_showcase/hotel_img.png",
        "video_mp4": "https://res.cloudinary.com/dormpccho/video/upload/f_mp4,q_auto/v1798645055/portfolio_showcase/hotel_vid.mp4",
        "video_url": "https://res.cloudinary.com/dormpccho/video/upload/v1798645055/portfolio_showcase/hotel_vid.webm",
        "app_media": None,
        "live_url": "",
    },
    {
        "slug": "uchenna-hotel",
        "title": "Uchenna Hotel & Resorts",
        "overline": "Editorial Luxury Hotel Platform",
        "category": "commerce",
        "category_label": "Commerce & Hospitality",
        "year": "2026",
        "summary": (
            "An editorial-grade hospitality web application designed for luxury stays across multiple resort branches. "
            "Built with refined serif typography, instant room-count telemetry, reservation lookup, and curated guest experiences."
        ),
        "highlights": ["Editorial Hospitality UI", "Real-Time Room & Guest Telemetry"],
        "tech": ["Django", "Cloudinary", "Python", "Custom Design System"],
        "image_url": "https://res.cloudinary.com/dormpccho/image/upload/v1798645057/portfolio_showcase/hotel2_img.png",
        "video_mp4": "https://res.cloudinary.com/dormpccho/video/upload/f_mp4,q_auto/v1798645062/portfolio_showcase/hotel2_vid.mp4",
        "video_url": "https://res.cloudinary.com/dormpccho/video/upload/v1798645062/portfolio_showcase/hotel2_vid.webm",
        "app_media": None,
        "live_url": "",
    },
    {
        "slug": "keystone-construction",
        "title": "Keystone Construction",
        "overline": "Architecture & Industrial Firm Website",
        "category": "corporate",
        "category_label": "Corporate & Logistics",
        "year": "2025",
        "summary": (
            "A corporate web platform for an architecture, renovation, and industrial construction company. "
            "Showcases multi-page service catalogs, completed global project galleries, project metrics, and inquiry workflows."
        ),
        "highlights": ["Service & Project Portfolio Showcase", "Client Inquiry & Quote Pipeline"],
        "tech": ["Django", "Bootstrap", "Python", "SMTP Email"],
        "image_url": "https://res.cloudinary.com/dormpccho/image/upload/v1798645047/portfolio_showcase/construct_img.png",
        "video_mp4": "https://res.cloudinary.com/dormpccho/video/upload/f_mp4,q_auto/v1798645050/portfolio_showcase/construct_vid.mp4",
        "video_url": "https://res.cloudinary.com/dormpccho/video/upload/v1798645050/portfolio_showcase/construct_vid.webm",
        "app_media": None,
        "live_url": "",
    },
    {
        "slug": "solvanta-courier",
        "title": "Solvanta Courier",
        "overline": "Global Logistics & Shipment Tracking",
        "category": "corporate",
        "category_label": "Corporate & Logistics",
        "year": "2026",
        "summary": (
            "An international freight and courier logistics web platform featuring instant tracking ID lookup, "
            "land/air/sea freight service breakdowns, booking information portals, and customer support flows."
        ),
        "highlights": ["Instant Tracking ID Lookup", "Land, Air & Sea Freight Portal"],
        "tech": ["Django", "Python", "SQLite", "Tracking Engine"],
        "image_url": "https://res.cloudinary.com/dormpccho/image/upload/v1798645063/portfolio_showcase/ship_img.png",
        "video_mp4": "https://res.cloudinary.com/dormpccho/video/upload/f_mp4,q_auto/v1798645066/portfolio_showcase/ship_vid.mp4",
        "video_url": "https://res.cloudinary.com/dormpccho/video/upload/v1798645066/portfolio_showcase/ship_vid.webm",
        "app_media": None,
        "live_url": "",
    },
    {
        "slug": "techwix-studio",
        "title": "Techwix IT Solutions",
        "overline": "Software Agency & Consultancy Web App",
        "category": "corporate",
        "category_label": "Corporate & Logistics",
        "year": "2025",
        "summary": (
            "A modern digital consultancy and software engineering agency website highlighting custom software delivery, "
            "hardware & IT service tiers, case studies, and interactive client onboarding sections."
        ),
        "highlights": ["Agency Service Catalog", "Interactive Case Study Sections"],
        "tech": ["Django", "HTML5/CSS3", "Swiper.js", "Python"],
        "image_url": "https://res.cloudinary.com/dormpccho/image/upload/v1798645067/portfolio_showcase/mytech_img.png",
        "video_mp4": "https://res.cloudinary.com/dormpccho/video/upload/f_mp4,q_auto/v1798645070/portfolio_showcase/mytech_vid.mp4",
        "video_url": "https://res.cloudinary.com/dormpccho/video/upload/v1798645070/portfolio_showcase/mytech_vid.webm",
        "app_media": None,
        "live_url": "",
    },
]


def index(request):
    return render(request, 'index.html', {'projects': FEATURED_PROJECTS})


def contact_view(request):
    if request.method == 'POST':
        try:
            data = json.loads(request.body)
            name = data.get('name')
            email = data.get('email')
            message = data.get('message')

            if not all([name, email, message]):
                return JsonResponse({"status": "error", "message": "All fields are required."}, status=400)

            subject = f"New Portfolio Contact from {name}"
            body = f"Name: {name}\nEmail: {email}\n\nMessage:\n{message}"
            send_mail(
                subject,
                body,
                settings.DEFAULT_FROM_EMAIL,
                ['jmarvelous437@gmail.com'],
                fail_silently=False,
            )

            return JsonResponse({"status": "success", "message": "Email sent successfully!"})
        except Exception as e:
            return JsonResponse({"status": "error", "message": str(e)}, status=500)

    return JsonResponse({"status": "error", "message": "Invalid request method."}, status=405)


def robots_txt(request):
    lines = [
        "User-Agent: *",
        "Disallow: /admin/",
        "Allow: /",
        "Sitemap: https://portfolio-mr-competent.vercel.app/sitemap.xml"
    ]
    return HttpResponse("\n".join(lines), content_type="text/plain")


def sitemap_xml(request):
    xml = """<?xml version="1.0" encoding="UTF-8"?>
<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">
  <url>
    <loc>https://portfolio-mr-competent.vercel.app/</loc>
    <changefreq>weekly</changefreq>
    <priority>1.0</priority>
  </url>
</urlset>"""
    return HttpResponse(xml, content_type="application/xml")
