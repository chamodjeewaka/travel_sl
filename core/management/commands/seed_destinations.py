from django.core.management.base import BaseCommand
from django.utils.text import slugify
from core.models import Destination

DATA = [
("Sigiriya","Central Province","Culture","Ancient history above the jungle canopy.","Climb the iconic rock fortress, explore its water gardens and discover one of Sri Lanka's most remarkable heritage sites.","https://images.unsplash.com/photo-1588258524675-c3e8c0c7d3f2?auto=format&fit=crop&w=1200&q=85","December to April","LKR 5,000–15,000",True),
("Ella","Uva Province","Nature","Misty hills, tea country and unforgettable views.","Walk to Little Adam's Peak, visit Nine Arch Bridge and enjoy the relaxed mountain-town atmosphere.","https://images.unsplash.com/photo-1500534623283-312aade485b7?auto=format&fit=crop&w=1200&q=85","January to May","LKR 6,000–18,000",True),
("Mirissa","Southern Province","Beach","Golden sands and a laid-back southern coast.","Spend slow days by the Indian Ocean, discover coastal cafés and enjoy the beautiful southern shoreline.","https://images.unsplash.com/photo-1500375592092-40eb2168fd21?auto=format&fit=crop&w=1200&q=85","November to April","LKR 7,000–20,000",True),
("Kandy","Central Province","Culture","A cultural capital wrapped in green hills.","Explore the Temple of the Sacred Tooth Relic, lakeside walks and the region's rich arts and traditions.","https://images.unsplash.com/photo-1548013146-72479768bada?auto=format&fit=crop&w=1200&q=85","December to April","LKR 5,000–16,000",False),
("Yala","Southern Province","Adventure","Wild landscapes and unforgettable wildlife encounters.","Discover Sri Lanka's dry-zone ecosystems and take a guided safari through the national park.","https://images.unsplash.com/photo-1516026672322-bc52d61a55d5?auto=format&fit=crop&w=1200&q=85","February to July","LKR 12,000–30,000",False),
("Galle Fort","Southern Province","Culture","Colonial lanes, ocean views and independent boutiques.","Wander the historic fort ramparts, browse galleries and watch the sunset over the sea.","https://images.unsplash.com/photo-1518509562904-e7ef99cdcc86?auto=format&fit=crop&w=1200&q=85","December to April","LKR 4,000–12,000",False),
]
class Command(BaseCommand):
    help = "Create the starter TravelMate destination collection."
    def handle(self, *args, **options):
        for name, location, category, short, desc, image, season, budget, featured in DATA:
            Destination.objects.update_or_create(slug=slugify(name), defaults={
                "name":name,"location":location,"category":category,"short_description":short,
                "description":desc,"image_url":image,"best_time":season,"estimated_budget":budget,"featured":featured})
        self.stdout.write(self.style.SUCCESS("TravelMate starter destinations are ready."))
