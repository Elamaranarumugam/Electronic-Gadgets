from django.urls import path
from . import views

urlpatterns = [
    path('home/', views.home, name='home'),
    path('signup/', views.signup, name='signup'),
    path('login/', views.login, name='login'),
    path('logout/', views.logout, name='logout'),

    # product detail
    path('product/<int:pk>/', views.productdetail, name='product-detail'),

    # cart
    path('add_to_cart/', views.add_to_cart, name='add_to_cart'),
    path('show_cart/', views.show_cart, name='show_cart'),

       path('plus_cart/<int:id>/', views.plus_cart, name='plus_cart'),
    path('minus_cart/<int:id>/', views.minus_cart, name='minus_cart'),
    path('remove_cart/<int:id>/', views.remove_cart, name='remove_cart'),
]