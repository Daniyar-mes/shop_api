from django.contrib import admin
from django.urls import path, include
from product import views

urlpatterns = [
    path('admin/', admin.site.urls),
    path('api/v1/products/', include('product.urls')),
    path('api/v1/users/', include('users.urls')),
    path('api/v1/categories/', views.CategoryViewSet.as_view({
        'get': 'list', 'post': 'create'
    })),
    path('api/v1/categories/<int:id>/', views.CategoryViewSet.as_view({
        'get': 'retrieve', 'put': 'update', 'delete': 'destroy'
    })),
    path('api/v1/reviews/', views.ReviewViewSet.as_view({
        'get': 'list', 'post': 'create'
    })),
    path('api/v1/reviews/<int:id>/', views.ReviewViewSet.as_view({
        'get': 'retrieve', 'put': 'update', 'delete': 'destroy'
    })),
]
