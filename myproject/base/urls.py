from django.urls import path
from . import views

urlpatterns=[
    path('', views.home, name='home'),
    path('cart/', views.cart, name='cart'),
    path('addtocart/<int:pk>/', views.addtocart, name='addtocart'),
    path('remove/<int:pk>/', views.remove, name='remove'),
    path('checkout/', views.checkout, name='checkout'),
    path('order_success/', views.order_success, name='order_success'),
    path('about/', views.about, name='about'),
    path('support/', views.support, name='support'),
    path('product/<int:pk>/', views.product_details, name='product_details'),
]