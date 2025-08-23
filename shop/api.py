#views ta3 api fiha les fonction 
from .models import *
from .serializers import *
from rest_framework.permissions import AllowAny  # type: ignore
from rest_framework import viewsets
from .models import *
from .serializers import *
# ViewSet pour Category
class CategoryViewSet(viewsets.ModelViewSet):
    queryset = Category.objects.all()
    serializer_class = CategorySerializer



# ViewSet pour Shop
class ShopViewSet(viewsets.ModelViewSet):
    queryset = Shop.objects.all()
    serializer_class = ShopSerializer


