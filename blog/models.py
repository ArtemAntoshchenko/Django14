from django.db import models

class Post(models.Model):
    title=models.CharField()
    content=models.CharField()
    created_at=models.DateField()
    updated_at=models.DateField()
    is_published=models.BooleanField(default=True)
