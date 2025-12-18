from django.contrib import admin
from .models import BetaApplication


@admin.register(BetaApplication)
class BetaApplicationAdmin(admin.ModelAdmin):
    list_display = ("email", "is_confirmed", "created_at")
    list_filter = ("is_confirmed",)
    ordering = ("-created_at",)
