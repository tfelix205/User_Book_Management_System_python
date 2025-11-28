from django.urls import path, include
from rest_framework.routers import DefaultRouter
from .views import WelcomeAPIView, BookViewSet


router = DefaultRouter()
router.register(r'books', BookViewSet)    # automatic URL routing 


urlpatterns = [
    path('welcome/', WelcomeAPIView.as_view(), name='welcom'),
    path('', include(router.urls)),
]
