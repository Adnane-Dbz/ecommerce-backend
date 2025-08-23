from rest_framework import serializers
from .models import *


class UtilSerializer(serializers.ModelSerializer):
    class Meta:
        model = Util
        fields = '__all__'

# Serializer pour Comment
class CommentSerializer(serializers.ModelSerializer):
    class Meta:
        model = Comment
        fields = '__all__'


class FavoritSerializer(serializers.ModelSerializer):
    class Meta:
        model = Favorit
        fields = '__all__'
