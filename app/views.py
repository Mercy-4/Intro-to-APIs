from django.shortcuts import render
from rest_framework import status
from rest_framework.response import Response
from rest_framework.views import APIView

from app.models import Product
from app.serializers import ProductSerializer


# Create your views here.


# functions to carry out these operations on our model (create, fetch, update, delete)
class ProductListAPIView(APIView):
    class ProductListAPIView(APIView):
        def get(self, request):
            products = Product.objects.all()  # start with all products

            # check if ?category=... was passed in the URL
            category = request.query_params.get("category")
            if category:
                # filter products by category (case-insensitive)
                products = products.filter(category__iexact=category)

            serializer = ProductSerializer(products, many=True)
            return Response(serializer.data)

    def post(self, request): #a function to save data/products
        serializer = ProductSerializer(data=request.data)
        if serializer.is_valid():
            serializer.save()
            return Response(serializer.data, status=status.HTTP_201_CREATED)
        return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)

    def delete(self, request):  # function to delete many products at once
        ids = request.data.get("ids", [])  # get the list of IDs from the request body

        if not ids or not isinstance(ids, list):
            return Response(
                {"error": "Please provide a non-empty list of product IDs."},
                status=status.HTTP_400_BAD_REQUEST
            )

        deleted_count, _ = Product.objects.filter(id__in=ids).delete()
        return Response(
            {"message": f"{deleted_count} product(s) deleted successfully."},
            status=status.HTTP_200_OK
        )



class ProductDetailAPIView(APIView): #its for when dealing with one product
    def get(self, request, pk): #function for fetching one product
        product = Product.objects.get(pk=pk) #mySQL command select * from products where id=id
        serializer = ProductSerializer(product)
        return Response(serializer.data)

    def put(self, request, pk): #function used to update a product
        product = Product.objects.get(pk=pk) #fetch the product first
        serializer = ProductSerializer(instance=product, data=request.data) #tell the serializer to update the product with data in the request
        if serializer.is_valid():
            serializer.save()
            return Response(serializer.data)
        return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)

    def delete(self, request, pk):
        product = Product.objects.get(id=pk)
        product.delete()
        return Response(status=status.HTTP_204_NO_CONTENT)


