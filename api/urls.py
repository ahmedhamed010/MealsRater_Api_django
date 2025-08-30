from django.urls import path, include
from rest_framework.routers import DefaultRouter
from .views import MealViewSet, RatingViewSet , UserViewSet

router = DefaultRouter()
router.register('Users' , UserViewSet)
router.register('Meals' , MealViewSet)
router.register('Ratings' , RatingViewSet)

urlpatterns = [
    path('' , include(router.urls)),
]
