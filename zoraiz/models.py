from django.db import models
from django.utils import timezone
from django.contrib.auth.models import User

# Create your models here.
class CoffeeVariety(models.Model):
    Coffee_TYPE_CHOICES = [
        ('AM', 'Americano'),
        ('LT', 'Latte'),
        ('CO', 'Cappuccino'),
        ('EO', 'Espresso'),
        ('MO', 'Mocha'),
    ]
    name = models.CharField(max_length=100)
    origin = models.CharField(max_length=100)
    image = models.ImageField(upload_to='coffee_images/')
    flavor_profile = models.TextField()
    created_at = models.DateTimeField(default=timezone.now)
    coffee_type = models.CharField(max_length=2, choices=Coffee_TYPE_CHOICES, default='AM' )
    description = models.TextField(default='Delicious coffee variety')
    price = models.DecimalField(max_digits=6, decimal_places=2, default=0.0)




    def __str__(self):
        return self.name
    
# One to Many Relationship with User
class CoffeeReview(models.Model):
    coffee = models.ForeignKey(CoffeeVariety, on_delete=models.CASCADE, related_name='reviews')
    user = models.ForeignKey(User, on_delete=models.CASCADE)
    rating = models.IntegerField()
    comment = models.TextField()
    created_at = models.DateTimeField(default=timezone.now)

    def __str__(self):
        return f"{self.user.username} - {self.coffee.name} Review"

## Many to Many Relationship with User

class Store(models.Model):
    name = models.CharField(max_length=100)
    location = models.CharField(max_length=200)
    coffee_varieties = models.ManyToManyField(CoffeeVariety, related_name='stores')

    def __str__(self):
        return self.name
    
## One to One Relationship 

class CoffeeCertificate(models.Model):
    coffee = models.OneToOneField(CoffeeVariety, on_delete=models.CASCADE, related_name='certificate')
    certificate_name = models.CharField(max_length=100)
    issued_by = models.CharField(max_length=100)
    issue_date = models.DateField()

    def __str__(self):
        return f"{self.coffee.name} - {self.certificate_name}"