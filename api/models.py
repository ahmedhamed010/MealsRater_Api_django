from django.db import models
from django.contrib.auth.models import User
from django.core.validators import MaxValueValidator  , MinValueValidator
import uuid

# Create your models here.

class Meal(models.Model):
    id = models.UUIDField(primary_key=True, default=uuid.uuid4, editable=False)
    title = models.CharField(max_length=100)
    description = models.TextField()

    def number_of_ratings(self):
        ratings = Rating.objects.filter(meal=self)
        return len(ratings)

    def average_rating(self):
        sum = 0
        ratings = Rating.objects.filter(meal=self)
        for x in ratings :
            sum += x.stars
        
        if len(ratings) > 0 :
            return sum / len(ratings)
        else:
            return 0

    def __str__(self):
        return self.title


class Rating(models.Model):
    uuid = models.UUIDField(default=uuid.uuid4, editable=False, unique=True)
    meal = models.ForeignKey(Meal , on_delete=models.CASCADE)
    user = models.ForeignKey(User , on_delete=models.CASCADE)
    stars = models.IntegerField(validators=[MinValueValidator(1) , MaxValueValidator(5)])
    def __str__(self):
        return f"{self.meal.title} - {self.user.username} ({self.stars}⭐)"





    class Meta:
        unique_together = (('user', 'meal'),)
        indexes = [
            models.Index(fields=['user', 'meal']),
        ]



