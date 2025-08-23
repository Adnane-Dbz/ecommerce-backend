
from django.shortcuts import get_object_or_404
from rest_framework.response import Response
from rest_framework import viewsets
from .models import *
from .serializers import *

from rest_framework import generics
from .models import Prod




class ProdViewSet(viewsets.ModelViewSet):
    queryset = Prod.objects.all()
    serializer_class = ProdSerializer

class ItemFlagViewSet(viewsets.ModelViewSet):
    queryset = ItemFlag.objects.all()
    serializer_class = ItemFlagSerializer

