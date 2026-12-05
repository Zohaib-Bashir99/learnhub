from django.urls import path,include
from rest_framework.routers import DefaultRouter
from .views import CourseViewSet,EnrollmentApiView
from pprint import pprint

router = DefaultRouter()
router.register('courses',CourseViewSet,basename='course')
router.register('enrollments',EnrollmentApiView,basename='enrollment')

urlpatterns = [
    path('',include(router.urls))
]
