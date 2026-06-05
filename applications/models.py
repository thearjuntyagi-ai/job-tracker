from django.conf import settings
from django.db import models
from django.urls import reverse
from django.utils import timezone


class JobApplication(models.Model):
    class Status(models.TextChoices):
        WISHLIST = "WISHLIST", "Wishlist"
        APPLIED = "APPLIED", "Applied"
        INTERVIEW = "INTERVIEW", "Interviewing"
        OFFER = "OFFER", "Offer"
        REJECTED = "REJECTED", "Rejected"

    class JobType(models.TextChoices):
        FULL_TIME = "FULL_TIME", "Full-time"
        INTERNSHIP = "INTERNSHIP", "Internship"
        PART_TIME = "PART_TIME", "Part-time"
        CONTRACT = "CONTRACT", "Contract"

    user = models.ForeignKey(
        settings.AUTH_USER_MODEL,
        on_delete=models.CASCADE,
        related_name="applications",
    )
    company = models.CharField(max_length=120)
    role = models.CharField(max_length=120)
    status = models.CharField(
        max_length=20, choices=Status.choices, default=Status.APPLIED
    )
    job_type = models.CharField(
        max_length=20, choices=JobType.choices, default=JobType.FULL_TIME
    )
    location = models.CharField(max_length=120, blank=True)
    salary = models.CharField(
        max_length=60, blank=True, help_text="e.g. ₹8-12 LPA or $90k"
    )
    link = models.URLField(blank=True, help_text="Link to the job posting")
    date_applied = models.DateField(default=timezone.now)
    deadline = models.DateField(
        null=True, blank=True, help_text="Application deadline or next follow-up date"
    )
    notes = models.TextField(blank=True)
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    class Meta:
        ordering = ["-date_applied", "-created_at"]

    def __str__(self):
        return f"{self.role} @ {self.company}"

    def get_absolute_url(self):
        return reverse("application_detail", kwargs={"pk": self.pk})

    @property
    def is_active(self):
        return self.status in {
            self.Status.WISHLIST,
            self.Status.APPLIED,
            self.Status.INTERVIEW,
        }

    @property
    def deadline_status(self):
        """Return 'overdue', 'soon', or '' for active apps with a deadline."""
        if not self.deadline or not self.is_active:
            return ""
        days = (self.deadline - timezone.localdate()).days
        if days < 0:
            return "overdue"
        if days <= 7:
            return "soon"
        return ""
