from django.db import models


class Poem(models.Model):
    title = models.CharField(max_length=200)
    author = models.CharField(max_length=120)
    theme = models.CharField(max_length=80)
    text = models.TextField()

    class Meta:
        ordering = ["title", "author"]

    def __str__(self):
        return f"{self.title} — {self.author}"
