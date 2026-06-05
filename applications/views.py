from django.contrib.auth.mixins import LoginRequiredMixin
from django.db.models import Count, Q
from django.urls import reverse_lazy
from django.utils import timezone
from django.views.generic import (
    ListView, DetailView, CreateView, UpdateView, DeleteView, TemplateView,
)
from datetime import timedelta

from .models import JobApplication
from .forms import JobApplicationForm


class OwnerQuerysetMixin(LoginRequiredMixin):
    """Restrict all access to the logged-in user's own records."""
    model = JobApplication

    def get_queryset(self):
        return JobApplication.objects.filter(user=self.request.user)


class DashboardView(LoginRequiredMixin, TemplateView):
    template_name = "applications/dashboard.html"

    def get_context_data(self, **kwargs):
        ctx = super().get_context_data(**kwargs)
        qs = JobApplication.objects.filter(user=self.request.user)

        # Counts per status (always include every status, even if zero)
        raw = dict(qs.values_list("status").annotate(c=Count("id")))
        status_counts = [
            {"key": key, "label": label, "count": raw.get(key, 0)}
            for key, label in JobApplication.Status.choices
        ]
        ctx["status_counts"] = status_counts
        ctx["total"] = qs.count()

        active_statuses = [
            JobApplication.Status.WISHLIST,
            JobApplication.Status.APPLIED,
            JobApplication.Status.INTERVIEW,
        ]
        ctx["active_count"] = qs.filter(status__in=active_statuses).count()
        ctx["offer_count"] = qs.filter(status=JobApplication.Status.OFFER).count()
        ctx["interview_count"] = qs.filter(status=JobApplication.Status.INTERVIEW).count()

        # Upcoming deadlines (next 7 days) + overdue, for active apps only
        today = timezone.localdate()
        soon = today + timedelta(days=7)
        ctx["upcoming"] = qs.filter(
            status__in=active_statuses,
            deadline__isnull=False,
            deadline__lte=soon,
        ).order_by("deadline")

        ctx["recent"] = qs[:5]
        # Chart data (labels + values + colors) for Chart.js
        ctx["chart_labels"] = [s["label"] for s in status_counts]
        ctx["chart_values"] = [s["count"] for s in status_counts]
        return ctx


class ApplicationListView(OwnerQuerysetMixin, ListView):
    template_name = "applications/application_list.html"
    context_object_name = "applications"
    paginate_by = 10

    def get_queryset(self):
        qs = super().get_queryset()
        self.search = self.request.GET.get("q", "").strip()
        self.status = self.request.GET.get("status", "").strip()
        if self.search:
            qs = qs.filter(
                Q(company__icontains=self.search) | Q(role__icontains=self.search)
            )
        if self.status:
            qs = qs.filter(status=self.status)
        return qs

    def get_context_data(self, **kwargs):
        ctx = super().get_context_data(**kwargs)
        ctx["search"] = self.search
        ctx["current_status"] = self.status
        ctx["status_choices"] = JobApplication.Status.choices
        return ctx


class ApplicationDetailView(OwnerQuerysetMixin, DetailView):
    template_name = "applications/application_detail.html"
    context_object_name = "application"


class ApplicationCreateView(OwnerQuerysetMixin, CreateView):
    form_class = JobApplicationForm
    template_name = "applications/application_form.html"
    success_url = reverse_lazy("application_list")

    def form_valid(self, form):
        form.instance.user = self.request.user
        return super().form_valid(form)

    def get_context_data(self, **kwargs):
        ctx = super().get_context_data(**kwargs)
        ctx["page_title"] = "Add Application"
        return ctx


class ApplicationUpdateView(OwnerQuerysetMixin, UpdateView):
    form_class = JobApplicationForm
    template_name = "applications/application_form.html"

    def get_context_data(self, **kwargs):
        ctx = super().get_context_data(**kwargs)
        ctx["page_title"] = "Edit Application"
        return ctx


class ApplicationDeleteView(OwnerQuerysetMixin, DeleteView):
    template_name = "applications/application_confirm_delete.html"
    success_url = reverse_lazy("application_list")
    context_object_name = "application"
