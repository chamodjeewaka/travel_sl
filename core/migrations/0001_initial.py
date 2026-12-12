import django.core.validators
import django.db.models.deletion
from django.conf import settings
from django.db import migrations, models

class Migration(migrations.Migration):
    initial = True
    dependencies = [migrations.swappable_dependency(settings.AUTH_USER_MODEL)]
    operations = [
        migrations.CreateModel(name='Destination', fields=[
            ('id', models.BigAutoField(auto_created=True, primary_key=True, serialize=False, verbose_name='ID')),
            ('name', models.CharField(max_length=120)), ('slug', models.SlugField(unique=True)),
            ('location', models.CharField(max_length=160)),
            ('category', models.CharField(choices=[('Beach','Beach'),('Nature','Nature'),('Culture','Culture'),('Adventure','Adventure'),('City','City')], default='Nature', max_length=30)),
            ('short_description', models.CharField(max_length=240)), ('description', models.TextField()),
            ('image_url', models.URLField(blank=True)), ('best_time', models.CharField(blank=True, max_length=120)),
            ('estimated_budget', models.CharField(blank=True, max_length=80)), ('featured', models.BooleanField(default=False)),
            ('created_at', models.DateTimeField(auto_now_add=True)),
        ], options={'ordering':['-featured','name']}),
        migrations.CreateModel(name='Review', fields=[
            ('id', models.BigAutoField(auto_created=True, primary_key=True, serialize=False, verbose_name='ID')),
            ('rating', models.PositiveSmallIntegerField(validators=[django.core.validators.MinValueValidator(1), django.core.validators.MaxValueValidator(5)])),
            ('title', models.CharField(max_length=120)), ('body', models.TextField(max_length=1200)),
            ('created_at', models.DateTimeField(auto_now_add=True)), ('updated_at', models.DateTimeField(auto_now=True)),
            ('destination', models.ForeignKey(on_delete=django.db.models.deletion.CASCADE, related_name='reviews', to='core.destination')),
            ('user', models.ForeignKey(on_delete=django.db.models.deletion.CASCADE, related_name='travel_reviews', to=settings.AUTH_USER_MODEL)),
        ], options={'ordering':['-created_at']}),
        migrations.CreateModel(name='Wishlist', fields=[
            ('id', models.BigAutoField(auto_created=True, primary_key=True, serialize=False, verbose_name='ID')),
            ('saved_at', models.DateTimeField(auto_now_add=True)),
            ('destination', models.ForeignKey(on_delete=django.db.models.deletion.CASCADE, related_name='saved_by', to='core.destination')),
            ('user', models.ForeignKey(on_delete=django.db.models.deletion.CASCADE, related_name='wishlist_items', to=settings.AUTH_USER_MODEL)),
        ], options={'ordering':['-saved_at']}),
        migrations.CreateModel(name='TripPlan', fields=[
            ('id', models.BigAutoField(auto_created=True, primary_key=True, serialize=False, verbose_name='ID')),
            ('title', models.CharField(max_length=140)), ('start_date', models.DateField()), ('end_date', models.DateField()),
            ('notes', models.TextField(blank=True, max_length=1500)), ('created_at', models.DateTimeField(auto_now_add=True)),
            ('destination', models.ForeignKey(on_delete=django.db.models.deletion.CASCADE, related_name='trip_plans', to='core.destination')),
            ('user', models.ForeignKey(on_delete=django.db.models.deletion.CASCADE, related_name='trip_plans', to=settings.AUTH_USER_MODEL)),
        ], options={'ordering':['start_date']}),
        migrations.AddConstraint(model_name='review', constraint=models.UniqueConstraint(fields=('destination','user'), name='one_review_per_user_destination')),
        migrations.AddConstraint(model_name='wishlist', constraint=models.UniqueConstraint(fields=('user','destination'), name='unique_wishlist_destination')),
    ]
