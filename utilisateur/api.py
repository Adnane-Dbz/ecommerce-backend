#views ta3 api fiha les fonction 
#from shop.serializers import ShopSerializer
from .models import *
from .serializers import *
from rest_framework.permissions import AllowAny  # type: ignore
from rest_framework import viewsets
# ViewSet pour Category
class UtilViewSet(viewsets.ModelViewSet):
    queryset = Util.objects.all()
    serializer_class = UtilSerializer
# ViewSet pour Comment
class CommentViewSet(viewsets.ModelViewSet):
    queryset = Comment.objects.all()
    serializer_class = CommentSerializer


class FavoritViewSet(viewsets.ModelViewSet):
    queryset = Favorit.objects.all()
    serializer_class = FavoritSerializer
