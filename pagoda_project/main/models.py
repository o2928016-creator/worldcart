from django.db import models

class Pagoda(models.Model):
    name = models.CharField(max_length=100)
    country = models.CharField(max_length=100)
    description = models.TextField()
    image = models.ImageField(upload_to='pagodas/')

    def __str__(self):
        return self.name
