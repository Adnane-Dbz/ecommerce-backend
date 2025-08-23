
from django.shortcuts import get_object_or_404
from rest_framework import viewsets
from .models import *
from .serializers import *
# ViewSet pour Category
class CategoryViewSet(viewsets.ModelViewSet):
    queryset = Category.objects.all()
    serializer_class = CategorySerializer

# ViewSet pour Shop
from rest_framework import viewsets
from rest_framework.response import Response
from django.shortcuts import get_object_or_404
from .models import Shop
from .serializers import ShopSerializer

class ShopViewSet(viewsets.ModelViewSet):
    queryset = Shop.objects.all()
    serializer_class = ShopSerializer

    def retrieve(self, request, pk=None):
        shop = get_object_or_404(Shop, pk=pk)
        serializer = self.get_serializer(shop)
        return Response(serializer.data)  # Utilisation correcte de Response
