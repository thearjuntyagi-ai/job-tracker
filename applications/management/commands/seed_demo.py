"""Populate the database with a demo user and sample applications.

Usage:  python manage.py seed_demo
Then log in with username 'demo' / password 'demopass123'.
"""
from datetime import timedelta
from django.core.management.base import BaseCommand
from django.contrib.auth.models import User
from django.utils import timezone
from applications.models import JobApplication


SAMPLES = [
    ("Google", "Backend Engineer Intern", "INTERVIEW", "INTERNSHIP", "Bengaluru", "Stipend ₹1L/mo", 3),
    ("Stripe", "Software Engineer", "APPLIED", "FULL_TIME", "Remote", "₹25-32 LPA", 6),
    ("Razorpay", "SDE-1 (Backend)", "OFFER", "FULL_TIME", "Bengaluru", "₹18 LPA", None),
    ("Zomato", "Data Engineer", "REJECTED", "FULL_TIME", "Gurugram", "", None),
    ("Atlassian", "Full-Stack Intern", "WISHLIST", "INTERNSHIP", "Remote", "", 1),
    ("Microsoft", "SWE Intern", "APPLIED", "INTERNSHIP", "Hyderabad", "Stipend", -2),
]


class Command(BaseCommand):
    help = "Create a demo user and sample job applications."

    def handle(self, *args, **options):
        user, created = User.objects.get_or_create(username="demo")
        if created:
            user.set_password("demopass123")
            user.save()
        user.applications.all().delete()
        today = timezone.localdate()
        for company, role, status, jtype, loc, salary, dl in SAMPLES:
            JobApplication.objects.create(
                user=user, company=company, role=role, status=status,
                job_type=jtype, location=loc, salary=salary,
                date_applied=today - timedelta(days=10),
                deadline=(today + timedelta(days=dl)) if dl is not None else None,
                notes="Sample entry created by seed_demo.",
            )
        self.stdout.write(self.style.SUCCESS(
            f"Seeded {len(SAMPLES)} applications. Log in as 'demo' / 'demopass123'."
        ))
