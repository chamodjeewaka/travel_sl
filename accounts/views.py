from django.contrib import messages
from django.contrib.auth import authenticate, login, logout
from django.contrib.auth.decorators import login_required
from django.contrib.auth.models import User
from django.core.exceptions import ValidationError
from django.contrib.auth.password_validation import validate_password
from django.db import transaction
from django.shortcuts import render, redirect
from .models import Profile

def login_view(request):
    if request.user.is_authenticated:
        return redirect("home")
    if request.method == "POST":
        username = request.POST.get("username", "").strip()
        password = request.POST.get("password", "")
        user = authenticate(request, username=username, password=password)
        if user:
            login(request, user)
            if not request.POST.get("remember"):
                request.session.set_expiry(0)
            messages.success(request, f"Welcome back, {user.first_name or user.username}!")
            return redirect(request.GET.get("next") or "home")
        messages.error(request, "Invalid username or password.")
    return render(request, "accounts/login.html")

def register_view(request):
    if request.user.is_authenticated:
        return redirect("home")
    if request.method == "POST":
        full_name = request.POST.get("full_name", "").strip()
        username = request.POST.get("username", "").strip()
        country = request.POST.get("country", "").strip()
        email = request.POST.get("email", "").strip().lower()
        phone = request.POST.get("phone", "").strip()
        password = request.POST.get("password", "")
        confirm = request.POST.get("confirm_password", "")
        picture = request.FILES.get("profile_picture")
        errors = []
        if not all([full_name, username, country, email, password, confirm]):
            errors.append("Please complete all required fields.")
        if password != confirm:
            errors.append("Passwords do not match.")
        if User.objects.filter(username__iexact=username).exists():
            errors.append("That username is already taken.")
        if User.objects.filter(email__iexact=email).exists():
            errors.append("That email address is already registered.")
        if picture and picture.size > 5 * 1024 * 1024:
            errors.append("Profile image must be smaller than 5 MB.")
        if picture and picture.content_type not in ("image/jpeg", "image/png", "image/webp"):
            errors.append("Profile image must be JPG, PNG or WEBP.")
        try:
            validate_password(password)
        except ValidationError as exc:
            errors.extend(exc.messages)
        if errors:
            for error in errors:
                messages.error(request, error)
            return render(request, "accounts/register.html")
        first, *rest = full_name.split()
        with transaction.atomic():
            user = User.objects.create_user(username=username, email=email, password=password,
                                            first_name=first, last_name=" ".join(rest))
            Profile.objects.create(user=user, country=country, phone=phone, profile_picture=picture)
        messages.success(request, "Your TravelMate account is ready. Please log in.")
        return redirect("login")
    return render(request, "accounts/register.html")

@login_required
def profile(request):
    profile_obj, _ = Profile.objects.get_or_create(user=request.user)
    if request.method == "POST":
        request.user.first_name = request.POST.get("first_name", "").strip()
        request.user.last_name = request.POST.get("last_name", "").strip()
        request.user.email = request.POST.get("email", "").strip()
        profile_obj.country = request.POST.get("country", "").strip()
        profile_obj.phone = request.POST.get("phone", "").strip()
        profile_obj.bio = request.POST.get("bio", "").strip()
        if request.FILES.get("profile_picture"):
            image = request.FILES["profile_picture"]
            if image.size > 5 * 1024 * 1024:
                messages.error(request, "Image must be smaller than 5 MB.")
                return redirect("profile")
            profile_obj.profile_picture = image
        request.user.save()
        profile_obj.save()
        messages.success(request, "Your profile has been updated.")
        return redirect("profile")
    return render(request, "accounts/profile.html", {"profile": profile_obj})

@login_required
def logout_view(request):
    if request.method == "POST":
        logout(request)
        messages.info(request, "You have been logged out.")
    return redirect("home")
