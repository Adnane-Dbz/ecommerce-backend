from rest_framework import serializers
from .models import *

from rest_framework import serializers
from django.conf import settings
from .models import Prod
from rest_framework import serializers
from django.contrib.sites.models import Site
from .models import Prod


class ProdSerializer(serializers.ModelSerializer):
      class Meta:
        model = Prod
        fields = '__all__'


class ItemFlagSerializer(serializers.ModelSerializer):
    class Meta:
        model = ItemFlag
        fields = '__all__'
