from django.urls import path
from . import views
# from .views import register_user

urlpatterns = [
    
    # Auth endpoints
    path('register/', views.register_user, name='register'),
    path('login/', views.login_user, name='login'),
    path('user/get/', views.get_current_user, name='getuser'),
    path('user/update/', views.update_user, name='updateuser'),
    path('users/<int:user_id>/toggle-role/', views.update_user_role)
]