from django.db import models

class Asset(models.Model):
    # Asset categories
    CATEGORY_CHOICES = [
        ('HARDWARE', 'Hardware'),
        ('SOFTWARE', 'Software'),
        ('LICENSE', 'License'),
    ]

    name = models.CharField(max_length=200, help_text="Name of the asset")
    category = models.CharField(max_length=20, choices=CATEGORY_CHOICES, default='HARDWARE')
    value = models.DecimalField(max_digits=10, decimal_places=2, help_text="Estimated value or cost")
    serial_number = models.CharField(max_length=100, unique=True, blank=True, null=True)
    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f"{self.name} ({self.category})"