from django.urls import path
from . import views

urlpatterns = [
    path("", views.waitlist_view, name="waitlist"),
    path(
        "accounts/confirm-email/<str:token>/",
        views.confirm_email_view,
        name="confirm_email",
    ),
]
