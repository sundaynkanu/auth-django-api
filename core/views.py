from django.shortcuts import get_object_or_404, render
from rest_framework.response import Response
from rest_framework.decorators import api_view, permission_classes, parser_classes
from .serializer import RestaurantSerializer, UpdateRestaurantSerializer, FoodItemSerializer, CategoriesSerializer
from .models import Restaurant, FoodItem, Categories
from drf_yasg.utils import swagger_auto_schema
from rest_framework import status
from rest_framework.permissions import IsAuthenticated
from rest_framework.parsers import MultiPartParser, FormParser
from authentication.permissions import IsAdminOrSuperAdmin


# Create your views here.

@swagger_auto_schema(method='post', request_body=RestaurantSerializer, responses={201: RestaurantSerializer})
@api_view(['POST'])
@permission_classes([IsAuthenticated])
@parser_classes([MultiPartParser])
def create_restaurant(request):
    data = request.data.copy()
    data["owner"] = request.user.id
    serializer = RestaurantSerializer(data=data)
    if serializer.is_valid():
            serializer.save(owner=request.user)   # Ensure owner is user
            return Response({
                  'message': 'restaurant created successfully',
                  'data': serializer.data}
                  , status=status.HTTP_201_CREATED)

    return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)


@swagger_auto_schema(method='GET', responses={200: RestaurantSerializer})
@api_view(['GET'])
# @permission_classes([IsAuthenticated])
def get_restaurant(request): 
    restaurants = Restaurant.objects.all()
    serializer = RestaurantSerializer(restaurants, many=True)
    return Response({
        'message': 'Restaurant retrieved successfully',
        'data': serializer.data
    }, status=status.HTTP_200_OK)



     
@swagger_auto_schema(method='patch', request_body=UpdateRestaurantSerializer, responses={200: RestaurantSerializer})
@api_view(['PATCH'])
@permission_classes([IsAuthenticated])
@parser_classes([MultiPartParser])
def update_restaurant(request, pk):
    try:
        restaurant = Restaurant.objects.get(pk=pk)
    except Restaurant.DoesNotExist:
        return Response({"error": "Restaurant not found"}, status=404)

    if restaurant.owner != request.user:
        return Response(
            {"error": "You do not have permission to update this restaurant"},
            status=status.HTTP_403_FORBIDDEN
        )

    serializer = UpdateRestaurantSerializer(restaurant, data=request.data, partial=True)  # allows partial updates
    if serializer.is_valid():
        serializer.save()
        return Response({
                "message": "Restaurant updated successfully",
                "data": serializer.data},status=status.HTTP_200_OK
        )
    return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)




@swagger_auto_schema(method='delete', operation_description="Delete a restaurant (owner only)",responses={204: "Restaurant deleted successfully"})
@api_view(['DELETE'])
@permission_classes([IsAuthenticated])
def delete_restaurant(request, pk):
    try:
        restaurant = Restaurant.objects.get(pk=pk)
    except Restaurant.DoesNotExist:
        return Response({"error": "Restaurant not found"}, status=404)

    if restaurant.owner != request.user:
        return Response(
            {"error": "You do not have permission to delete this restaurant"},
            status=status.HTTP_403_FORBIDDEN
        )
    restaurant.delete()

    return Response(
        {"message": "Restaurant deleted successfully"},
        status=status.HTTP_204_NO_CONTENT
    )


# VIEWS FOR FOOD ITEM
@swagger_auto_schema(method='post', request_body=FoodItemSerializer, responses={201: FoodItemSerializer})
@api_view(['POST'])
@permission_classes([IsAdminOrSuperAdmin])
def create_food_item(request):
    # only admin & super admin can reach here
    serializer = FoodItemSerializer(data=request.data)
    serializer.is_valid(raise_exception=True)
    food_item = serializer.save()
    return Response({
        'data': FoodItemSerializer(food_item).data,
        'message': 'Fooditem created successfully'
    }, status=status.HTTP_201_CREATED)

@swagger_auto_schema(method='GET', responses={200: FoodItemSerializer})
@api_view(['GET'])
def get_food_items(request):
    fooditem = FoodItem.objects.all()
    serializer = FoodItemSerializer(fooditem, many=True)

    return Response({
        'message': 'fooditem gotten successfully',
        'data': serializer.data
    }, status= status.HTTP_200_OK)

@swagger_auto_schema(method='patch',request_body=FoodItemSerializer,responses={200: FoodItemSerializer})
@api_view(['PATCH'])
@permission_classes([IsAdminOrSuperAdmin])
def update_food_item(request, pk):
    food_item = get_object_or_404(FoodItem, pk=pk)

    # THIS triggers has_object_permission
    request.user.has_perm('', food_item)

    serializer = FoodItemSerializer(food_item,data=request.data,partial=True)
    serializer.is_valid(raise_exception=True)
    serializer.save()

    return Response({
            'message': 'Food item updated successfully',
            'data': serializer.data
            }
    )

@swagger_auto_schema(method='delete', responses={204: 'Food item deleted'})
@api_view(['DELETE'])
@permission_classes([IsAdminOrSuperAdmin])
def delete_food_item(request, pk):
    food_item = get_object_or_404(FoodItem, pk=pk)

    # Object-level permission check
    request.user.has_perm('', food_item)

    food_item.delete()

    return Response(
        {'message': 'Food item deleted successfully'},
        status=status.HTTP_204_NO_CONTENT
    )



# VIEWS FOR CATEGORIES
@swagger_auto_schema(method='post', request_body=CategoriesSerializer, responses={201: CategoriesSerializer})
@api_view(['POST'])
# @permission_classes([IsAdminOrSuperAdmin])
def create_categories(request):
    # only admin & super admin can reach here
    serializer = CategoriesSerializer(data=request.data)
    serializer.is_valid(raise_exception=True)
    Categories= serializer.save()
    return Response({
        'data': CategoriesSerializer(Categories).data,
        'message': 'Category created successfully'
    }, status=status.HTTP_201_CREATED)


# accounts/views.py




