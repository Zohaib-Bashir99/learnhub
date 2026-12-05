from django.urls import path,include
from rest_framework.routers import DefaultRouter
from .views import CourseViewSet
from pprint import pprint

router = DefaultRouter()
router.register('courses',CourseViewSet,basename='course')

urlpatterns = [
    path('',include(router.urls))
]
