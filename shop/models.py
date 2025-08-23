from django.db import models
from django.utils.text import slugify

from utilisateur.models import Util

class Category(models.Model):

    name = models.CharField(max_length=150)
    def __str__(self):
        return self.name
    class Meta:
        verbose_name_plural = 'Categories'


        
class Shop(models.Model):
    name = models.CharField(max_length=150)
    owner = models.ForeignKey(Util, on_delete=models.CASCADE, related_name='shops')
    address = models.TextField()
    country_code = models.CharField(max_length=2)
    city = models.CharField(max_length=100)
    phone_number = models.CharField(max_length=15, 
    null=True, default='000000000')
    phone_number_2 = models.CharField(max_length=15, null=True, blank=True)
    slug = models.SlugField(unique=True)
    logo = models.URLField(max_length=200, null=True, blank=True)
    background = models.URLField(max_length=200, null=True, blank=True)
    
    
    category = models.ManyToManyField(Category, related_name='shops', blank=True)

    def __str__(self):
        return self.name
    def save(self, *args, **kwargs):
        if not self.slug:
            self.slug = slugify(self.name)
        original_slug = self.slug
        counter = 1
        while Shop.objects.filter(slug=self.slug).exists():
            self.slug = f"{original_slug}-{counter}"
            counter += 1
        super().save(*args, **kwargs)


