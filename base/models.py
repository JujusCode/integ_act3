from django.db import models

class Record(models.Model):
    text = models.TextField()

    def __str__(self):
        return self.text[:50]  # first 50 chars for display
