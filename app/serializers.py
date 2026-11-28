# serializers == translator (translates data to json and json to object to be displayed)
from rest_framework import serializers

from app.models import Product


class ProductSerializer(serializers.ModelSerializer):
    class Meta:
        model = Product
        fields = '__all__' #specifies the fields to be displayed in the frontend [you can mention the fields you want displayed in an array

        #functions to carry out these operations on our model

