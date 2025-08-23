from django.urls import path, include
from rest_framework.routers import DefaultRouter
from .views import *

router = DefaultRouter()
router.register(r'user', UtilViewSet)
router.register(r'Itemcomments', CommentViewSet)


urlpatterns = [
    path('', include(router.urls)),
    path('favoris/<int:user_id>/', UserFavorisListView.as_view(), name='list_favoris'),
    path('favoris/', UserFavorisView.as_view(), name='add_favoris'),
    path('favoris/<int:user_id>/<int:prod_id>/', UserFavorisDeleteView.as_view(), name='delete_favoris'),
    path('login/', UserLoginView.as_view(), name='user-login'),
]
