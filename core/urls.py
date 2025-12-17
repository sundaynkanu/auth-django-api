from django.urls import path
from . import views

urlpatterns = [
    path('create/restaurant/', views.create_restaurant, name= 'create restaurant'),
    path('get/restaurant/', views.get_restaurant, name='get restaurant'),
    path('update/restaurant/', views.update_restaurant, name='update restaurant'),
    path('delete/restaurant/', views.delete_restaurant, name='delete restaurant'),
    path('create/fooditem/', views.create_food_item, name='create fooditem'),
    path('get/fooditem/', views.get_food_items, name='get fooditems'),
    path('update/fooditem/', views.update_food_item, name='update fooditems'),
    path('delete/fooditem/', views.delete_food_item, name='delete fooditems'),
    path('create/categories', views.create_categories, name='create categories')
]