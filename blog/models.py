from django.db import models
from django.utils import timezone

class Post(models.Model):
    title = models.CharField(max_length=250)
    slug = models.SlugField(max_length=250)
    body = models.TextField()
    publish = models.DateTimeFiled(default=timezone.now)
    created = models.DateTimeField(auto_now_add=true)


    class Meta:
        ordering = ['-publish']
        indexes = [
            models.Index(field=['-publish'])
        ]


    def _str_(self):
        return self.title


