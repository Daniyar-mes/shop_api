from django.shortcuts import render
from rest_framework.decorators import api_view
from rest_framework.response import Response
from rest_framework import status
from .models import Product, Category, Review
from .serializers import (
    ProductSerializer,
    ProductDetailSerializer,
    ProductReviewsSerializer,
    CategorySerializer,
    CategoryDetailSerializer,
    ReviewSerializer,
    ReviewDetailSerializer,
)


@api_view(http_method_names=['GET'])
def products_list_api_view(request):
    products = Product.objects.all()
    data = ProductSerializer(products, many=True).data

    return Response(
        data=data,
        status=status.HTTP_202_ACCEPTED
    )


@api_view(http_method_names=['GET'])
def products_detail_api_view(request, id):
    try:
        product = Product.objects.get(id=id)
    except Product.DoesNotExist:
        return Response(status=status.HTTP_404_NOT_FOUND,
                        data={'error': 'product not found!'})
    data = ProductDetailSerializer(product, many=False).data
    return Response(data=data)


@api_view(http_method_names=['GET'])
def categories_list_api_view(request):
    categories = Category.objects.all()
    data = CategorySerializer(categories, many=True).data

    return Response(
        data=data,
        status=status.HTTP_202_ACCEPTED
    )


@api_view(http_method_names=['GET'])
def categories_detail_api_view(request, id):
    try:
        category = Category.objects.get(id=id)
    except Category.DoesNotExist:
        return Response(status=status.HTTP_404_NOT_FOUND,
                        data={'error': 'category not found!'})
    data = CategoryDetailSerializer(category, many=False).data
    return Response(data=data)


@api_view(http_method_names=['GET'])
def reviews_list_api_view(request):
    reviews = Review.objects.all()
    data = ReviewSerializer(reviews, many=True).data

    return Response(
        data=data,
        status=status.HTTP_202_ACCEPTED
    )


@api_view(http_method_names=['GET'])
def reviews_detail_api_view(request, id):
    try:
        review = Review.objects.get(id=id)
    except Review.DoesNotExist:
        return Response(status=status.HTTP_404_NOT_FOUND,
                        data={'error': 'review not found!'})
    data = ReviewDetailSerializer(review, many=False).data
    return Response(data=data)

@api_view(http_method_names=['GET'])
def products_reviews_list_api_view(request):
    products = Product.objects.all()
    data = ProductReviewsSerializer(products, many=True).data

    return Response(
        data=data,
        status=status.HTTP_200_OK
    )