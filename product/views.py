from django.db import transaction
from rest_framework import status
from rest_framework.generics import ListAPIView, ListCreateAPIView, RetrieveUpdateDestroyAPIView
from rest_framework.pagination import PageNumberPagination
from rest_framework.response import Response
from rest_framework.viewsets import ModelViewSet

from .models import Product, Category, Review
from .permissions import IsModerator, IsRegularUserOrReadOnly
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
from common.validators import validate_user_age


class TotalPagination(PageNumberPagination):
    def get_paginated_response(self, data):
        return Response({
            'total': self.page.paginator.count,
            'next': self.get_next_link(),
            'previous': self.get_previous_link(),
            'results': data,
        })


# --- PRODUCTS ---

class ProductListAPIView(ListCreateAPIView):
    queryset = Product.objects.all()
    serializer_class = ProductSerializer
    pagination_class = TotalPagination
    permission_classes = [IsModerator | IsRegularUserOrReadOnly]

    def post(self, request, *args, **kwargs):
        validate_user_age(request)
        serializer = ProductValidateSerializer(data=request.data)
        serializer.is_valid(raise_exception=True)

        with transaction.atomic():
            product = Product.objects.create(
            title=serializer.validated_data.get('title'),
            description=serializer.validated_data.get('description'),
            price=serializer.validated_data.get('price'),
            category_id=serializer.validated_data.get('category_id')
        )

        return Response(data=ProductDetailSerializer(product).data,
                        status=status.HTTP_201_CREATED)


class ProductDetailAPIView(RetrieveUpdateDestroyAPIView):
    queryset = Product.objects.all()
    serializer_class = ProductDetailSerializer
    lookup_field = 'id'
    permission_classes = [IsModerator | IsRegularUserOrReadOnly]

    def put(self, request, *args, **kwargs):
        product = self.get_object()
        serializer = ProductValidateSerializer(data=request.data)
        serializer.is_valid(raise_exception=True)

        with transaction.atomic():
            product.title = serializer.validated_data.get('title')
            product.description = serializer.validated_data.get('description')
            product.price = serializer.validated_data.get('price')
            product.category_id = serializer.validated_data.get('category_id')
            product.save()

        return Response(data=ProductDetailSerializer(product).data,
                        status=status.HTTP_200_OK)


class ProductReviewsListAPIView(ListAPIView):
    queryset = Product.objects.all()
    serializer_class = ProductReviewsSerializer
    pagination_class = TotalPagination


# --- CATEGORIES ---

class CategoryViewSet(ModelViewSet):
    queryset = Category.objects.all()
    serializer_class = CategorySerializer
    lookup_field = 'id'
    pagination_class = TotalPagination

    def create(self, request, *args, **kwargs):
        serializer = CategoryValidateSerializer(data=request.data)
        serializer.is_valid(raise_exception=True)

        with transaction.atomic():
            category = Category.objects.create(
                name=serializer.validated_data.get('name')
            )

        return Response(data=CategoryDetailSerializer(category).data,
                        status=status.HTTP_201_CREATED)

    def update(self, request, *args, **kwargs):
        category = self.get_object()
        serializer = CategoryValidateSerializer(data=request.data)
        serializer.is_valid(raise_exception=True)

        with transaction.atomic():
            category.name = serializer.validated_data.get('name')
            category.save()

        return Response(data=CategoryDetailSerializer(category).data,
                        status=status.HTTP_200_OK)


# --- REVIEWS ---

class ReviewViewSet(ModelViewSet):
    queryset = Review.objects.all()
    serializer_class = ReviewSerializer
    lookup_field = 'id'
    pagination_class = TotalPagination

    def create(self, request, *args, **kwargs):
        serializer = ReviewValidateSerializer(data=request.data)
        serializer.is_valid(raise_exception=True)

        with transaction.atomic():
            review = Review.objects.create(
                text=serializer.validated_data.get('text'),
                stars=serializer.validated_data.get('stars'),
                product_id=serializer.validated_data.get('product_id')
            )

        return Response(data=ReviewDetailSerializer(review).data,
                        status=status.HTTP_201_CREATED)

    def update(self, request, *args, **kwargs):
        review = self.get_object()
        serializer = ReviewValidateSerializer(data=request.data)
        serializer.is_valid(raise_exception=True)

        with transaction.atomic():
            review.text = serializer.validated_data.get('text')
            review.stars = serializer.validated_data.get('stars')
            review.product_id = serializer.validated_data.get('product_id')
            review.save()

        return Response(data=ReviewDetailSerializer(review).data,
                        status=status.HTTP_200_OK)
