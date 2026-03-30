from django.db import models

class Tag(models.Model):
    name = models.CharField(max_length=50)
    slug = models.SlugField(unique=True, db_index=True)

    def __str__(self):
        return self.name
