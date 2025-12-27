import os
from django.core.management.base import BaseCommand
from inventory.models import Component  # Replace 'inventory' with your app name
from dotenv import load_dotenv

# Load environment variables (similar to 'dotenv/config' in TS)
load_dotenv()

class Command(BaseCommand):
    help = "💎 Seeding jewelry components..."

    def handle(self, *args, **options):
        # 1. Check if DATABASE_URL exists (equivalent to your check in TS)
        if not os.getenv("DATABASE_URL"):
            self.stdout.write(self.style.ERROR("❌ ERROR: DATABASE_URL is not defined in your environment."))
            return

        self.stdout.write("💎 Seeding jewelry components...")

        # 2. Replicate upsert logic using update_or_create()
        # This retrieves the object if it exists (via the unique ID) or creates it.
        component, created = Component.objects.update_or_create(
            id='initial-hook-1',  # Unique identifier
            defaults={
                'name': "14k Gold French Hook",
                'type': "SETTING",
                'material': "14k Gold",
                'supplier_url': "https://example.com/hooks",
                'cost_per_unit': 4.50,
                'stock_level': 100,
            }
        )

        if created:
            self.stdout.write(self.style.SUCCESS(f"✅ Seeded: {component.name}"))
        else:
            self.stdout.write(self.style.WARNING(f"ℹ️ Already existed: {component.name}"))