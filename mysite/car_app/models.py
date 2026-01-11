from django.core.validators import MaxValueValidator, MinValueValidator
from django.db import models
from phonenumber_field.formfields import PhoneNumberField


class UserProfile(AttributeError):
    age =  models.PositiveSmallIntegerField(validators=[MaxValueValidator(130), MinValueValidator(18)], null=True, blank=True)
    phone_number = PhoneNumberField(null=True, blank=True)
    USER_ROLE = (
        ('client', 'client'),
        ('seller', 'seller')
    )
    role = models.CharField(max_length=10, choices=USER_ROLE, default='client')


class Marka(models.Model):
    marka_name = models.CharField(max_length=32)

class CarModel(models.Model):
    model_name = models.CharField(max_length=32)
    marka = models.ForeignKey(Marka, on_delete=models.CASCADE)

class Car(models.Model):
    car_name = models.CharField(max_length=32)
    car_marka = models.ForeignKey(Marka, on_delete=models.CASCADE)
    car_model = models.ForeignKey(CarModel, on_delete=models.CASCADE)
    year =  models.PositiveSmallIntegerField(validators=[MaxValueValidator(2025), MinValueValidator(1990)])
    millage = models.PositiveSmallIntegerField()
    price = models.DecimalField(max_digits=10, decimal_places=2)
    color = models.CharField(max_length=32)
    volume = models.DecimalField(max_digits=4, decimal_places=2)
    have = models.BooleanField(default=True)
    description = models.TextField(null=True, blank=True)
    image = models.ImageField(upload_to='car_image/')
    video = models.FileField(upload_to='car_video/')

class CarImage(models.Model):
    car = models.ForeignKey(Car, on_delete=models.CASCADE, related_name='all_image_car')
    car_image = models.ImageField('car_images/')


'''CRUD
drf, .env,
en ru +1,
filter(marka, model, year, price от до)
permission (акк жок окууса болот)
django allauth +github +google
swagger
req.txt
> github > tg
'''