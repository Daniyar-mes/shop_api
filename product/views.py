from rest_framework.decorators import api_view
from django.db import transaction
from rest_framework.response import Response
from rest_framework import status
from .models import Product, Category, Review
from .serializers import (
    ProductSerializer,
    ProductDetailSerializer,
    ProductReviewsSerializer,
    ProductValidateSerializer,
    CategorySerializer,
    CategoryDetailSerializer,
    CategoryValidateSerializer,
    ReviewSerializer,
    ReviewDetailSerializer,
    ReviewValidateSerializer,
)


# --- PRODUCTS ---

@api_view(http_method_names=['GET', 'POST'])
def products_list_api_view(request):
    if request.method == 'GET':
        products = Product.objects.all()
        data = ProductSerializer(products, many=True).data
        return Response(data=data, status=status.HTTP_200_OK)

    elif request.method == 'POST':
        serializer = ProductValidateSerializer(data=request.data)
        if not serializer.is_valid():
            return Response(status=status.HTTP_400_BAD_REQUEST,
                            data=serializer.errors)

        with transaction.atomic():
            product = Product.objects.create(
                title=serializer.validated_data.get('title'),
                description=serializer.validated_data.get('description'),
                price=serializer.validated_data.get('price'),
                category_id=serializer.validated_data.get('category_id')
            )

        return Response(data=ProductDetailSerializer(product).data,
                        status=status.HTTP_201_CREATED)


@api_view(http_method_names=['GET', 'PUT', 'DELETE'])
def products_detail_api_view(request, id):
    try:
        product = Product.objects.get(id=id)
    except Product.DoesNotExist:
        return Response(status=status.HTTP_404_NOT_FOUND,
                        data={'error': 'product not found!'})

    if request.method == 'GET':
        data = ProductDetailSerializer(product, many=False).data
        return Response(data=data)

    elif request.method == 'PUT':
        serializer = ProductValidateSerializer(data=request.data)
        if not serializer.is_valid():
            return Response(status=status.HTTP_400_BAD_REQUEST,
                            data=serializer.errors)

        with transaction.atomic():
            product.title = serializer.validated_data.get('title')
            product.description = serializer.validated_data.get('description')
            product.price = serializer.validated_data.get('price')
            product.category_id = serializer.validated_data.get('category_id')
            product.save()

        return Response(data=ProductDetailSerializer(product).data,
                        status=status.HTTP_200_OK)

    elif request.method == 'DELETE':
        product.delete()
        return Response(status=status.HTTP_204_NO_CONTENT)


@api_view(http_method_names=['GET'])
def products_reviews_list_api_view(request):
    products = Product.objects.all()
    data = ProductReviewsSerializer(products, many=True).data
    return Response(data=data, status=status.HTTP_200_OK)


# --- CATEGORIES ---

@api_view(http_method_names=['GET', 'POST'])
def categories_list_api_view(request):
    if request.method == 'GET':
        categories = Category.objects.all()
        data = CategorySerializer(categories, many=True).data
        return Response(data=data, status=status.HTTP_200_OK)

    elif request.method == 'POST':
        serializer = CategoryValidateSerializer(data=request.data)
        if not serializer.is_valid():
            return Response(status=status.HTTP_400_BAD_REQUEST,
                            data=serializer.errors)

        with transaction.atomic():
            category = Category.objects.create(
                name=serializer.validated_data.get('name')
            )

        return Response(data=CategoryDetailSerializer(category).data,
                        status=status.HTTP_201_CREATED)


@api_view(http_method_names=['GET', 'PUT', 'DELETE'])
def categories_detail_api_view(request, id):
    try:
        category = Category.objects.get(id=id)
    except Category.DoesNotExist:
        return Response(status=status.HTTP_404_NOT_FOUND,
                        data={'error': 'category not found!'})

    if request.method == 'GET':
        data = CategoryDetailSerializer(category, many=False).data
        return Response(data=data)

    elif request.method == 'PUT':
        serializer = CategoryValidateSerializer(data=request.data)
        if not serializer.is_valid():
            return Response(status=status.HTTP_400_BAD_REQUEST,
                            data=serializer.errors)

        with transaction.atomic():
            category.name = serializer.validated_data.get('name')
            category.save()

        return Response(data=CategoryDetailSerializer(category).data,
                        status=status.HTTP_200_OK)

    elif request.method == 'DELETE':
        category.delete()
        return Response(status=status.HTTP_204_NO_CONTENT)


# --- REVIEWS ---

@api_view(http_method_names=['GET', 'POST'])
def reviews_list_api_view(request):
    if request.method == 'GET':
        reviews = Review.objects.all()
        data = ReviewSerializer(reviews, many=True).data
        return Response(data=data, status=status.HTTP_200_OK)

    elif request.method == 'POST':
        serializer = ReviewValidateSerializer(data=request.data)
        if not serializer.is_valid():
            return Response(status=status.HTTP_400_BAD_REQUEST,
                            data=serializer.errors)

        with transaction.atomic():
            review = Review.objects.create(
                text=serializer.validated_data.get('text'),
                stars=serializer.validated_data.get('stars'),
                product_id=serializer.validated_data.get('product_id')
            )

        return Response(data=ReviewDetailSerializer(review).data,
                        status=status.HTTP_201_CREATED)


@api_view(http_method_names=['GET', 'PUT', 'DELETE'])
def reviews_detail_api_view(request, id):
    try:
        review = Review.objects.get(id=id)
    except Review.DoesNotExist:
        return Response(status=status.HTTP_404_NOT_FOUND,
                        data={'error': 'review not found!'})

    if request.method == 'GET':
        data = ReviewDetailSerializer(review, many=False).data
        return Response(data=data)

    elif request.method == 'PUT':
        serializer = ReviewValidateSerializer(data=request.data)
        if not serializer.is_valid():
            return Response(status=status.HTTP_400_BAD_REQUEST,
                            data=serializer.errors)

        with transaction.atomic():
            review.text = serializer.validated_data.get('text')
            review.stars = serializer.validated_data.get('stars')
            review.product_id = serializer.validated_data.get('product_id')
            review.save()

        return Response(data=ReviewDetailSerializer(review).data,
                        status=status.HTTP_200_OK)

    elif request.method == 'DELETE':
        review.delete()
        return Response(status=status.HTTP_204_NO_CONTENT)
