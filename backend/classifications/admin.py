from django.contrib import admin
from classifications.models import Classification

@admin.register(Classification)
class ClassificationAdmin(admin.ModelAdmin):
    list_display = ("title", "owner", "team", "status", "created_at")
    list_filter = ("status", "created_at")
    search_fields = ("title", "owner__email")
    readonly_fields = ("result_image", "error_message", "created_at", "updated_at")
