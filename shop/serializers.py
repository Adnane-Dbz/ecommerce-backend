from rest_framework import serializers
from .models import *

# Serializer pour Category
class CategorySerializer(serializers.ModelSerializer):
    class Meta:
        model = Category
        fields = '__all__'



# Serializer pour Shop
class ShopSerializer(serializers.ModelSerializer):
    owner = serializers.CharField(source='owner.user_name', read_only=True)
    category = serializers.SlugRelatedField(
        many=True,
        read_only=True,
        slug_field='name'
    )

    class Meta:
        model = Shop
        fields = [
            'id', 'name', 'address', 'country_code', 'city', 
            'phone_number', 'phone_number_2', 'slug', 'owner', 
             'category'
        ]
