from .models import Profile, Order

from rest_framework import serializers

from django.contrib.auth.models import User

class RegisterSerializer(serializers.ModelSerializer):
   class Meta:
        model = User
        fields = ['username','password']
        extra_kwargs = {"password": {"write_only": True}}
        
   def create(self, validated_data):
      user = User(
            username=validated_data["username"],
        )
      user.set_password(validated_data["password"])
      user.save()
      return user
    
class UserSerializer(serializers.ModelSerializer):
    class Meta:
        model = User
        fields = ["id", "username"]
      
class ProfileSerializer(serializers.ModelSerializer):
  user = UserSerializer(read_only=True)
  class Meta:
    model = Profile
    fields = ['id', 'user', 'name', 'email', 'address', 'contact']
    read_only_fields = ['user']
    
class OrderSerializer(serializers.ModelSerializer):
  profile = ProfileSerializer(read_only=True)
  class Meta:
    model = Order
    fields = '__all__'
    read_only_fields = ['profile','created_at','status']