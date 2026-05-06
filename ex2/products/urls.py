"""URL configuration for the products app."""

from django.urls import path

from . import views

app_name = 'products'

urlpatterns = [
    path('', views.ProductListView.as_view(), name='product-list'),
    path('new/', views.ProductCreateView.as_view(), name='product-create'),
    path('<int:pk>/modify/', views.ProductUpdateView.as_view(), name='product-update'),
    path('<int:pk>/delete/', views.ProductDeleteView.as_view(), name='product-delete'),
]
