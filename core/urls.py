from django.urls import path
from . import views
urlpatterns = [
    path("", views.home, name="home"),
    path("destinations/", views.destination_list, name="destination_list"),
    path("destinations/<slug:slug>/", views.destination_detail, name="destination_detail"),
    path("destinations/<slug:slug>/review/", views.review_create, name="review_create"),
    path("reviews/<int:pk>/delete/", views.review_delete, name="review_delete"),
    path("destinations/<slug:slug>/save/", views.wishlist_toggle, name="wishlist_toggle"),
    path("wishlist/", views.wishlist, name="wishlist"),
    path("trips/", views.trip_planner, name="trip_planner"),
    path("trips/<int:pk>/delete/", views.trip_delete, name="trip_delete"),
    path("contact/", views.contact, name="contact"),
]
