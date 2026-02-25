from django.db import models
from users.models import User, Team


class Classification(models.Model):
    STATUS_CHOICES = [
        ("pending", "Ожидание"),
        ("processing", "Обработка"),
        ("done", "Готово"),
        ("error", "Ошибка"),
    ]

    owner = models.ForeignKey(User, on_delete=models.CASCADE, related_name="classifications")
    team = models.ForeignKey(Team, on_delete=models.SET_NULL, null=True, blank=True, related_name="classifications")
    title = models.CharField(max_length=255, blank=True)
    original_image = models.ImageField(upload_to="originals/")
    result_image = models.ImageField(upload_to="results/", null=True, blank=True)
    status = models.CharField(max_length=20, choices=STATUS_CHOICES, default="pending")
    error_message = models.TextField(blank=True)
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    class Meta:
        verbose_name = "Классификация"
        verbose_name_plural = "Классификации"
        ordering = ["-created_at"]

    def __str__(self):
        return f"{self.owner.email} — {self.title or self.pk}"
