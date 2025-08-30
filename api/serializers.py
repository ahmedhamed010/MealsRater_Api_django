from rest_framework import serializers
from .models import Meal , Rating
from django.contrib.auth.models import User
from rest_framework.authtoken.models import Token


class UserSerializer(serializers.ModelSerializer):
    class Meta:
        model = User
        fields = ['id' , 'username' , 'password']
        extra_kwargs = {'password': {'write_only': True , 'required':True}}
    
    def create(self , validated_data):
        user = User(username=validated_data['username'])
        user.set_password(validated_data['password'])
        user.save()
        Token.objects.create(user=user)
        return user



class MealSerializer(serializers.ModelSerializer):
    class Meta:
        model = Meal
        fields = ['id' , 'title' , 'description' , 'number_of_ratings' , 'average_rating']



class RatingSerializer(serializers.ModelSerializer):
    meal = serializers.StringRelatedField()
    class Meta:
        model = Rating
        fields = ['id' , 'meal' , 'user' , 'stars']


