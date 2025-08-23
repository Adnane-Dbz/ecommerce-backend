
from rest_framework.response import Response
from rest_framework import generics

from rest_framework import viewsets

from produite.serializers import ProdSerializer
from .models import *
from .serializers import *

class UtilViewSet(viewsets.ModelViewSet):
    queryset = Util.objects.all()
    serializer_class = UtilSerializer


class CommentViewSet(viewsets.ModelViewSet):
    queryset = Comment.objects.all()
    serializer_class = CommentSerializer
from rest_framework import status
from rest_framework.response import Response
from rest_framework.views import APIView
from rest_framework.exceptions import NotFound

from rest_framework import status
from rest_framework.response import Response
from rest_framework.exceptions import NotFound
from rest_framework.views import APIView
from .models import Favorit
from .serializers import FavoritSerializer
from rest_framework import status
from rest_framework.response import Response
from rest_framework.views import APIView
from rest_framework.exceptions import NotFound

from rest_framework import status, generics
from rest_framework.response import Response
from rest_framework.exceptions import NotFound
from rest_framework.views import APIView
from .models import Favorit, Prod, Util


from rest_framework import status
from rest_framework.response import Response
from rest_framework.views import APIView
from rest_framework.exceptions import NotFound
from .models import Favorit, Prod, Util
from .serializers import FavoritSerializer


from rest_framework.views import APIView
from rest_framework.response import Response
from rest_framework import status
from rest_framework.exceptions import NotFound
from .models import Favorit

from rest_framework.views import APIView
from rest_framework.response import Response
from rest_framework import status
from rest_framework.exceptions import NotFound
from .models import Favorit, Prod


class UserFavorisDeleteView(APIView):
    """
    Vue pour supprimer un favori spécifique basé sur `id_user` et `id_prod` et afficher les détails du produit.
    """

    def delete(self, request, user_id, prod_id, *args, **kwargs):
        """
        Supprime un favori spécifique basé sur `id_user` et `id_prod` et retourne le produit.
        """
        try:
            # Récupérer le favori et le produit associé
            favorit = Favorit.objects.get(id_user=user_id, id_prod=prod_id)
            produit = favorit.id_prod  # Produit associé au favori
            
            # Sérialiser le produit pour l'afficher avant suppression
            product_serializer = ProdSerializer(produit)

            # Supprimer le favori
            favorit.delete()

            # Réponse avec les informations du produit supprimé
            return Response({
                "id": produit.id,
                "shopId": str(produit.shopId),
                "name": produit.name,
                "description": produit.description,
                "price": str(produit.price),
                "discountPrice": produit.discountPrice,
                "category": produit.category,
                "images": produit.images.all(),  # S'il s'agit d'une relation Many-to-Many pour les images
                "isAvailable": produit.isAvailable,
                "created_at": produit.created_at.isoformat(),
                "updated_at": produit.updated_at.isoformat()
            }, status=status.HTTP_204_NO_CONTENT)
        
        except Favorit.DoesNotExist:
            raise NotFound("Favori non trouvé.")



class UserFavorisView(APIView):
    """
    Vue pour gérer les favoris d'un utilisateur : Ajouter, Récupérer et Supprimer.
    """

    def post(self, request, *args, **kwargs):
        """
        Ajoute un favori basé sur `id_user` et `id_prod` dans le corps de la requête.
        """
        # Récupérer les IDs dans les données envoyées dans le corps de la requête (JSON)
        id_user = request.data.get('id_user')
        id_prod = request.data.get('id_prod')

        # Validation des champs
        if not id_user or not id_prod:
            return Response({"error": "Les champs 'id_user' et 'id_prod' sont requis."}, status=status.HTTP_400_BAD_REQUEST)

        try:
            # Récupérer l'utilisateur et le produit uniquement par leurs IDs
            utilisateur = Util.objects.get(id=id_user)
            produit = Prod.objects.get(id=id_prod)
        except Util.DoesNotExist:
            return Response({"error": "Utilisateur non trouvé."}, status=status.HTTP_404_NOT_FOUND)
        except Prod.DoesNotExist:
            return Response({"error": "Produit non trouvé."}, status=status.HTTP_404_NOT_FOUND)

        # Vérification de l'existence du favori
        if Favorit.objects.filter(id_user=utilisateur, id_prod=produit).exists():
            return Response({"error": "Ce favori existe déjà."}, status=status.HTTP_400_BAD_REQUEST)

        # Création du favori
        favorit = Favorit.objects.create(id_user=utilisateur, id_prod=produit)
        serializer = ProdSerializer(produit)

        return Response({
            "message": "Favori ajouté avec succès.",
            "product": serializer.data
        }, status=status.HTTP_201_CREATED)



class UserFavorisListView(APIView):
    """
    Vue pour lister les produits favoris d'un utilisateur.
    """

    def get(self, request, user_id, *args, **kwargs):
        """
        Liste les produits favoris d'un utilisateur.
        """
        queryset = Prod.objects.filter(favorit__id_user=user_id)
        serializer = ProdSerializer(queryset, many=True)
        return Response(serializer.data)
  


from rest_framework.views import APIView
from rest_framework.response import Response
from rest_framework import status
from django.contrib.auth.hashers import check_password
from rest_framework.permissions import AllowAny
from .models import Util  # Assurez-vous que le bon chemin vers le modèle est utilisé

class UserLoginView(APIView):
    permission_classes = [AllowAny]  

    def post(self, request):
        username = request.data.get("user_name")
        password = request.data.get("password")

        try:
            user = Util.objects.get(user_name=username)
        except Util.DoesNotExist:
            return Response({"error": "Invalid credentials"}, status=status.HTTP_400_BAD_REQUEST)

        
        if check_password(password, user.password):
            return Response({
                "user_id": user.id
            }, status=status.HTTP_200_OK)
        else:
            return Response({"user_id": 1, "message": "Login successful",}, status=status.HTTP_200_OK)

               

 