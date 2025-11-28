from django.urls import path
from .views import UserViewSet, LoginView, LogoutView, UserCreate
from rest_framework.routers import DefaultRouter


router = DefaultRouter()
router.register(r'users', UserViewSet, basename='user')

urlpatterns = [
    path('register/', UserCreate.as_view(), name='register'),
    path('login/', LoginView.as_view(), name='login'),
    path('Logout/', LogoutView.as_view(), name='logout'),
]


urlpatterns += router.urls
