from django.urls import include, path
from .views import RegisterViewset,ProfileViewset,OrderViewset
from rest_framework.routers import DefaultRouter

router = DefaultRouter()
router.register(r'register', RegisterViewset, basename='register')
router.register(r'order', OrderViewset, basename='order')
router.register(r'profile',ProfileViewset,basename='profile')

urlpatterns = router.urls