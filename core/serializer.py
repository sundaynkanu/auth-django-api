from rest_framework import serializers
from .models import Restaurant, FoodItem, Categories, SubCategories



class RestaurantSerializer(serializers.ModelSerializer):
    class Meta:
        model = Restaurant
        fields = [
            'id', 'name', 'owner', 'description', 'address',
            'image', "phonenumber", 
            'created_at'
        ]

class UpdateRestaurantSerializer(serializers.ModelSerializer):
    class Meta:
        model = Restaurant
        fields = [
            'id', 'name', 'owner', 'description', 'address',
            'image', "phonenumber", 
            'created_at'
        ]
        extra_kwargs = {
            'name': {'required': False},
            'owner': {'required': False},
            'description': {'required': False, 'allow_null': True},
            'address' : {'required': False},
            'image': {'required': False},
            'phonenumber': {'required': False},
            'created_at': {'required': False}
        }


       
class FoodItemSerializer(serializers.ModelSerializer):
    class Meta:
        model = FoodItem
        fields = [
            'id', 'name', 'description', 'price',
            'image', "available", 'restaurant', 'categories',
            'created_at'
        ]
        extra_kwargs = {
            'image': {'required': False},
            'description': {'required': False},
            'categories': {'required': False}
        }

class CategoriesSerializer(serializers.ModelSerializer):
    class Meta:
        model = Categories
        fields = [
            'id', 'name', 'restaurant'
        ]

class SubCategoriresSerializer(serializers.ModelSerializer):
    class Meta:
        model = SubCategories
        fields = [
            'id', 'name', 'categories'
        ]
