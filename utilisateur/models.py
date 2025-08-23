from django.contrib.auth.models import AbstractUser, Group, Permission
from django.db import models
from django.utils.timezone import now

from produite.models import Prod



class Util(models.Model):
    user_name = models.CharField(max_length=20)
    email = models.EmailField(unique=True)
    phone_number = models.CharField(max_length=10)
    password = models.CharField(max_length=128,null=False)
    adress = models.TextField(max_length=128, default='Adresse inconnue')
    profileImage = models.URLField(max_length=200, null=True, blank=True)
    created_at = models.DateTimeField(default=now)
    updated_at = models.DateTimeField(auto_now=True)
    role =  models.CharField(max_length=20)
    isRegistered = models.BooleanField(default=False)

    def __str__(self):
        return self.user_name


class Comment(models.Model):
    item_id = models.IntegerField() # Correspond à itemId
    id_user  = models.IntegerField()   # Lien avec la table Utilisateur
    content = models.TextField()
    created_at = models.DateTimeField(default=now,null=True)
    is_edited = models.BooleanField(default=False)
    def __str__(self):
        return f'Comment by {self.user_name} on item {self.item_id}'

    class Meta:
        ordering = ['-created_at']

class Favorit(models.Model):
    id_user = models.ForeignKey(Util, on_delete=models.CASCADE)
    id_prod = models.ForeignKey(Prod, on_delete=models.CASCADE)
    date_ajout = models.DateTimeField(auto_now_add=True)
    class Meta:
        unique_together = ('id_user', 'id_prod')  

    def __str__(self):
        return f"{self.id_user.user_name} - {self.id_prod.name}"