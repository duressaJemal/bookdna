from django.db import models

from .utils import generate_token

class BetaApplication(models.Model):
    
    email = models.EmailField(unique=True)
    is_confirmed = models.BooleanField(default=False)
    confirmation_token = models.CharField(max_length=64, unique=True)
    created_at = models.DateTimeField(auto_now_add=True)
    confirmed_at = models.DateTimeField(null=True, blank=True)

    def save(self, *args, **kwargs):
        if not self.confirmation_token:
            self.confirmation_token = generate_token()
        super().save(*args, **kwargs)

    def __str__(self):
        return self.email
