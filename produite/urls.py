from django.urls import path, include
from rest_framework.routers import DefaultRouter
from .views import *
from django.conf.urls.static import static
router = DefaultRouter()
router.register(r'Items', ProdViewSet)
router.register(r'ItemFlag', ItemFlagViewSet)

urlpatterns = [
    path('', include(router.urls)),
 
]
if settings.DEBUG:
    urlpatterns += static(settings.MEDIA_URL, document_root=settings.MEDIA_ROOT)