# admin.py
from django.contrib import admin
from .models import Order, Profile

@admin.register(Order)
class OrderAdmin(admin.ModelAdmin):
    list_display = ('id', 'profile', 'status', 'created_at')
    list_filter = ('status',)
    search_fields = ('profile__user__username',)
    ordering = ('-created_at',)

@admin.register(Profile)
class ProfileAdmin(admin.ModelAdmin):
    list_display = ('user', 'contact', 'address')
