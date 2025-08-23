#views ta3 api fiha les fonction 
#from shop.serializers import ShopSerializer
from django.shortcuts import get_object_or_404
from .models import *
from .serializers import *
import
from rest_framework.permissions import AllowAny  # type: ignore
from rest_framework import viewsets

class ProdViewSet(viewsets.ModelViewSet):
    queryset = Prod.objects.all()
    serializer_class = ProdSerializer


class ItemFlagViewSet(viewsets.ModelViewSet):
    queryset = ItemFlag.objects.all()
    serializer_class = ItemFlagSerializer