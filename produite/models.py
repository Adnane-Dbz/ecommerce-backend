from django.db import models
from django.utils.timezone import now
from django.conf import settings
from django.urls import reverse
class Prod(models.Model):
    shopId = models.CharField(max_length=255)
    name = models.CharField(max_length=255,default='')
    description = models.TextField()
    price = models.DecimalField(max_digits=10, decimal_places=3)
    discountPrice = models.DecimalField(max_digits=10, decimal_places=2, null=True, blank=True)
    category = models.CharField(max_length=255)
    images = models.JSONField(default=list,null=True)
    isAvailable = models.BooleanField(default=True)
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)
    nhb=models.ImageField
    def __str__(self):
        return self.name
    

    
class ItemFlag(models.Model):
    item_id = models.CharField(max_length=255)
    user_id = models.CharField(max_length=255)
    reason = models.CharField(max_length=255)
    description = models.TextField()
    created_at = models.DateTimeField(default=now)
    status = models.CharField(max_length=255, default='pending')

    def __str__(self):
        return f"{self.item_id} flagged by {self.user_id} ({self.status})"
