from django.urls import path
from . import views

urlpatterns = [
    path('', views.ProductListAPIView.as_view()),
    path('<int:id>/', views.ProductDetailAPIView.as_view()),
    path('reviews/', views.ProductReviewsListAPIView.as_view()),
]
