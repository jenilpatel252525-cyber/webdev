from django.db import models
from django.contrib.auth.models import User

class Profile(models.Model):
    user = models.OneToOneField(User, on_delete=models.CASCADE)
    name = models.TextField()
    email = models.EmailField()
    address = models.TextField()
    contact = models.CharField(max_length=10)

    def __str__(self):
        return self.user.username


class Order(models.Model):
    class Status(models.TextChoices):
        PICKUP = 'pickup', 'Pickup'
        WASHING = 'washing', 'Washing'
        DRYING = 'drying', 'Drying'
        READY = 'ready', 'Ready'
        OUT_FOR_DELIVERY = 'out_for_delivery', 'Out for Delivery'
        DELIVERED = 'delivered', 'Delivered'

    profile = models.ForeignKey(Profile, on_delete=models.CASCADE)
    created_at = models.DateTimeField(auto_now_add=True)
    pickup_time = models.DateTimeField()
    delivery_time = models.DateTimeField()
    status = models.CharField(
        max_length=20,
        choices=Status.choices,
        default=Status.PICKUP
    )

    def __str__(self):
        return f"Order #{self.id} - {self.profile.user.username}"
