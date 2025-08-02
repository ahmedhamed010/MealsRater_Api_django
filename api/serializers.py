from rest_framework import serializers
from .models import Meal , Rating


class MealSerializer(serializers.ModelSerializer):
    class Meta:
        model = Meal
        fields = ['id' , 'title' , 'description']


class RatingSerializer(serializers.ModelSerializer):
    meal = serializers.StringRelatedField()
    class Meta:
        model = Rating
        fields = ['id' , 'meal' , 'user' , 'stars']

