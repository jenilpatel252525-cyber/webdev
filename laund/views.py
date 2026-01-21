from django.forms import ValidationError
from django.shortcuts import render

from .models import Profile,Order

from rest_framework import viewsets, permissions, status, serializers

from django.contrib.auth.models import User

from .serializers import RegisterSerializer,OrderSerializer,ProfileSerializer

# Create your views here.

class RegisterViewset(viewsets.ModelViewSet):
  serializer_class=RegisterSerializer
  permission_classes=[permissions.AllowAny]
  queryset=User.objects.all()
  
class ProfileViewset(viewsets.ModelViewSet):
  serializer_class=ProfileSerializer
  permission_classes=[permissions.IsAuthenticated]
  queryset=Profile.objects.all()
  
  def get_queryset(self):
      return Profile.objects.filter(user=self.request.user)
  
  def perform_create(self, serializer):
      if Profile.objects.filter(user=self.request.user).exists():
          raise ValidationError("Profile already exists")
      serializer.save(user=self.request.user)
      
class OrderViewset(viewsets.ModelViewSet):
  serializer_class=OrderSerializer
  permission_classes=[permissions.IsAuthenticated]
  queryset=Order.objects.all()
  
  def get_queryset(self):
      profile=Profile.objects.get(user=self.request.user)
      return Order.objects.filter(profile=profile)
  
  def perform_create(self, serializer):
      profile=Profile.objects.get (user=self.request.user)
      serializer.save(profile=profile)