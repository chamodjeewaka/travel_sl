from django.contrib import admin
from .models import Destination, Review, Wishlist, TripPlan

@admin.register(Destination)
class DestinationAdmin(admin.ModelAdmin):
    list_display = ("name", "location", "category", "featured")
    list_filter = ("category", "featured")
    search_fields = ("name", "location", "description")
    prepopulated_fields = {"slug": ("name",)}

@admin.register(Review)
class ReviewAdmin(admin.ModelAdmin):
    list_display = ("destination", "user", "rating", "created_at")
    list_filter = ("rating", "created_at")
    search_fields = ("destination__name", "user__username", "title")

admin.site.register(Wishlist)
admin.site.register(TripPlan)
