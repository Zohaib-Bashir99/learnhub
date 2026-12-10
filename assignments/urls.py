from django.urls import path
from rest_framework.routers import DefaultRouter
from .views import AssignmentViewSet

router = DefaultRouter()
router.register('assignments',AssignmentViewSet,basename='assignment')

urlpatterns = []

urlpatterns += router.urls

