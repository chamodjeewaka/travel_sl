from django.contrib import messages
from django.contrib.auth.decorators import login_required
from django.core.mail import send_mail
from django.db.models import Avg, Count, Q
from django.shortcuts import get_object_or_404, redirect, render
from django.conf import settings
from django.utils import timezone
from .models import Destination, Review, Wishlist, TripPlan

def home(request):
    destinations = Destination.objects.annotate(avg_rating=Avg("reviews__rating"), review_count=Count("reviews")).filter(featured=True)[:3]
    recent_reviews = Review.objects.select_related("user", "destination")[:4]
    return render(request, "core/home.html", {"destinations": destinations, "recent_reviews": recent_reviews})

def destination_list(request):
    qs = Destination.objects.annotate(avg_rating=Avg("reviews__rating"), review_count=Count("reviews"))
    query = request.GET.get("q", "").strip()
    category = request.GET.get("category", "").strip()
    if query:
        qs = qs.filter(Q(name__icontains=query) | Q(location__icontains=query) | Q(short_description__icontains=query))
    if category:
        qs = qs.filter(category=category)
    return render(request, "core/destinations.html", {"destinations": qs, "query": query, "category": category, "categories": Destination.CATEGORY_CHOICES})

def destination_detail(request, slug):
    destination = get_object_or_404(Destination.objects.annotate(avg_rating=Avg("reviews__rating"), review_count=Count("reviews")), slug=slug)
    user_review = None
    saved = False
    if request.user.is_authenticated:
        user_review = Review.objects.filter(destination=destination, user=request.user).first()
        saved = Wishlist.objects.filter(destination=destination, user=request.user).exists()
    return render(request, "core/destination_detail.html", {"destination": destination, "user_review": user_review, "saved": saved, "reviews": destination.reviews.select_related("user")})

@login_required
def review_create(request, slug):
    destination = get_object_or_404(Destination, slug=slug)
    if request.method == "POST":
        rating = request.POST.get("rating", "")
        title = request.POST.get("title", "").strip()
        body = request.POST.get("body", "").strip()
        try: rating = int(rating)
        except (TypeError, ValueError): rating = 0
        if rating not in range(1, 6) or not title or not body:
            messages.error(request, "Add a title, review and rating from 1 to 5.")
        else:
            Review.objects.update_or_create(destination=destination, user=request.user,
                defaults={"rating": rating, "title": title, "body": body})
            messages.success(request, "Your review has been saved.")
    return redirect("destination_detail", slug=slug)

@login_required
def review_delete(request, pk):
    review = get_object_or_404(Review, pk=pk, user=request.user)
    slug = review.destination.slug
    if request.method == "POST":
        review.delete()
        messages.success(request, "Your review has been deleted.")
    return redirect("destination_detail", slug=slug)

@login_required
def wishlist_toggle(request, slug):
    destination = get_object_or_404(Destination, slug=slug)
    if request.method == "POST":
        item, created = Wishlist.objects.get_or_create(user=request.user, destination=destination)
        if not created:
            item.delete()
            messages.info(request, "Removed from your saved destinations.")
        else:
            messages.success(request, "Destination added to your wishlist.")
    return redirect("destination_detail", slug=slug)

@login_required
def wishlist(request):
    items = Wishlist.objects.filter(user=request.user).select_related("destination")
    return render(request, "core/wishlist.html", {"items": items})

@login_required
def trip_planner(request):
    if request.method == "POST":
        title = request.POST.get("title", "").strip()
        destination_id = request.POST.get("destination")
        start = request.POST.get("start_date")
        end = request.POST.get("end_date")
        notes = request.POST.get("notes", "").strip()
        try:
            destination = Destination.objects.get(pk=destination_id)
            from datetime import date
            start_date, end_date = date.fromisoformat(start), date.fromisoformat(end)
            if not title or end_date < start_date or start_date < timezone.localdate():
                raise ValueError
            TripPlan.objects.create(user=request.user, title=title, destination=destination, start_date=start_date, end_date=end_date, notes=notes)
            messages.success(request, "Your trip has been added to the planner.")
            return redirect("trip_planner")
        except (Destination.DoesNotExist, ValueError, TypeError):
            messages.error(request, "Please check the trip details and dates.")
    plans = TripPlan.objects.filter(user=request.user).select_related("destination")
    return render(request, "core/trip_planner.html", {"plans": plans, "destinations": Destination.objects.all()})

@login_required
def trip_delete(request, pk):
    plan = get_object_or_404(TripPlan, pk=pk, user=request.user)
    if request.method == "POST":
        plan.delete()
        messages.success(request, "Trip removed.")
    return redirect("trip_planner")

def contact(request):
    if request.method == "POST":
        name = request.POST.get("name", "").strip()
        email = request.POST.get("email", "").strip()
        message = request.POST.get("message", "").strip()
        if not name or not email or not message:
            messages.error(request, "Please complete your name, email and message.")
        else:
            try:
                send_mail(f"TravelMate message from {name}", f"From: {name} <{email}>\n\n{message}",
                          settings.DEFAULT_FROM_EMAIL, [settings.CONTACT_RECEIVER_EMAIL], fail_silently=False)
                messages.success(request, "Your message has been sent. Thank you!")
            except Exception:
                messages.error(request, "Email is not configured yet. Please try again later.")
        return redirect("home")
    return redirect("home")
