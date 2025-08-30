from django.shortcuts import render
from rest_framework import viewsets , status
from .models import Meal , Rating
from .serializers import MealSerializer , RatingSerializer , UserSerializer
from rest_framework.decorators import action
from rest_framework.response import Response
from django.http import request
from django.contrib.auth.models import User
from rest_framework.authentication import TokenAuthentication
from rest_framework.permissions import AllowAny , IsAuthenticated , IsAdminUser , IsAuthenticatedOrReadOnly

# Create your views here.


class UserViewSet(viewsets.ModelViewSet):
    queryset = User.objects.all()
    serializer_class = UserSerializer
    authentication_classes = (TokenAuthentication , )
    permission_classes = (AllowAny , )


class MealViewSet(viewsets.ModelViewSet):
    queryset = Meal.objects.all()
    serializer_class = MealSerializer

    authentication_classes = (TokenAuthentication)
    permission_classes = (IsAuthenticated , )


    @action(methods=['POST'] , detail=True)
    def rate_meal(self , request , pk=None):
        if 'stars' in request.data and 'username' in request.data:
            try :
                meal = Meal.objects.get(id=pk)
                user = request.data
                stars = int(request.data['stars'])
                
                try:
                    # Update existing rating
                    rating = Rating.objects.get(meal=meal , user=user)
                    rating.stars = stars
                    rating.save()
                    message = 'Meal Rate Update'
                    status_code = status.HTTP_200_OK
                    
                except Rating.DoesNotExist :
                    # Create New Rating
                    rating = Rating.objects.create(meal=meal , user=user , stars=stars)
                    message = 'Meal Rate Created'
                    status_code = status.HTTP_201_CREATED

                serializer = RatingSerializer(rating)
                return Response({'message': message , 'result':serializer.data} , status=status_code)
            except Meal.DoesNotExist :
                return Response({'error':'Meal Not Found'} , status=status.HTTP_404_NOT_FOUND)
            except User.DoesNotExist :
                return Response({'error':'User Not Found'} , status=status.HTTP_404_NOT_FOUND)
        else :
            return Response({'error':'stars and username required'} , status=status.HTTP_400_BAD_REQUEST)



    # @action(methods=['POST'] , detail=True)
    # def rate_meal(self , request , pk=None):
    #     if 'stars' in request.data:
    #         '''
    #         create or update
    #         '''
    #         meal = Meal.objects.get(id = pk)
    #         username = request.data['username']
    #         stars = request.data['stars']
    #         user = User.objects.get(username=username)
    #         try:
    #             # Update
    #             rating = Rating.objects.get(user=user.id , meal=meal.id)
    #             rating.stars = stars
    #             rating.save()
    #             serializer = RatingSerializer(rating , many=False)
    #             json = {
    #                 'message' : 'Meal Rate Update',
    #                 'result' : serializer.data
    #             }
    #             return Response( json , status=status.HTTP_400_BAD_REQUEST)
            
    #         except :
    #             # Create
    #             rating = Rating.objects.create(user=user , meal=meal , stars=stars)
    #             serializer = RatingSerializer(rating , many=False)
    #             json = {
    #                 'message' : 'Meal Rate Update',
    #                 'result' : serializer.data
    #             }
    #         return Response( json , status=status.HTTP_200_OK)
            
    #     else:
    #         json = {
    #             'message' : 'stars not provided'
    #         }
    #         return Response( json , status=status.HTTP_400_BAD_REQUEST)


class RatingViewSet(viewsets.ModelViewSet):
    queryset = Rating.objects.all()
    serializer_class = RatingSerializer

    authentication_classes = (TokenAuthentication , )
    permission_classes = (IsAuthenticated)

    def update(self , request , *args , **kwargs):
        response = {
            'message' : 'This is not how You Should create/update rating',
        }
        return Response(response , status=status.HTTP_400_BAD_REQUEST)


    def create(self , request , *args , **kwargs):
        response = {
            'message' : 'This is not how You Should create/update rating',
        }
        return Response(response , status=status.HTTP_400_BAD_REQUEST)

