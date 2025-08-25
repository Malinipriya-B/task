from django.db import models

# Create your models here.
class Tasks(models.Model):
    title=models.CharField(max_length=100,unique=True)
    description=models.TextField()
    status=models.CharField(max_length=200)
    priority=models.CharField(max_length=100)

    def __str__(self):
      return self.title
