from django.conf import settings
from django.core.validators import MinValueValidator, MaxValueValidator
from django.db import models
from django.urls import reverse

class Destination(models.Model):
    CATEGORY_CHOICES = [("Beach","Beach"),("Nature","Nature"),("Culture","Culture"),("Adventure","Adventure"),("City","City")]
    name = models.CharField(max_length=120)
    slug = models.SlugField(unique=True)
    location = models.CharField(max_length=160)
    category = models.CharField(max_length=30, choices=CATEGORY_CHOICES, default="Nature")
    short_description = models.CharField(max_length=240)
    description = models.TextField()
    image_url = models.CharField(blank=True)
    best_time = models.CharField(max_length=120, blank=True)
    estimated_budget = models.CharField(max_length=80, blank=True)
    featured = models.BooleanField(default=False)
    created_at = models.DateTimeField(auto_now_add=True)
    class Meta:
        ordering = ["-featured", "name"]
    def __str__(self): return self.name
    def get_absolute_url(self): return reverse("destination_detail", args=[self.slug])

class Review(models.Model):
    destination = models.ForeignKey(Destination, on_delete=models.CASCADE, related_name="reviews")
    user = models.ForeignKey(settings.AUTH_USER_MODEL, on_delete=models.CASCADE, related_name="travel_reviews")
    rating = models.PositiveSmallIntegerField(validators=[MinValueValidator(1), MaxValueValidator(5)])
    title = models.CharField(max_length=120)
    body = models.TextField(max_length=1200)
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)
    class Meta:
        ordering = ["-created_at"]
        constraints = [models.UniqueConstraint(fields=["destination", "user"], name="one_review_per_user_destination")]
    def __str__(self): return f"{self.destination} - {self.rating}/5 by {self.user}"

class Wishlist(models.Model):
    user = models.ForeignKey(settings.AUTH_USER_MODEL, on_delete=models.CASCADE, related_name="wishlist_items")
    destination = models.ForeignKey(Destination, on_delete=models.CASCADE, related_name="saved_by")
    saved_at = models.DateTimeField(auto_now_add=True)
    class Meta:
        constraints = [models.UniqueConstraint(fields=["user", "destination"], name="unique_wishlist_destination")]
        ordering = ["-saved_at"]
    def __str__(self): return f"{self.user} saved {self.destination}"

class TripPlan(models.Model):
    user = models.ForeignKey(settings.AUTH_USER_MODEL, on_delete=models.CASCADE, related_name="trip_plans")
    title = models.CharField(max_length=140)
    destination = models.ForeignKey(Destination, on_delete=models.CASCADE, related_name="trip_plans")
    start_date = models.DateField()
    end_date = models.DateField()
    notes = models.TextField(blank=True, max_length=1500)
    created_at = models.DateTimeField(auto_now_add=True)
    class Meta: ordering = ["start_date"]
    def __str__(self): return f"{self.title} - {self.user}"
