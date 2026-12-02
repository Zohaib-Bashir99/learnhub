from django.shortcuts import render
from rest_framework.viewsets import ModelViewSet
from .models import Course
from .serializers import CourseSerializer
# Create your views here.

class CourseViewSet(ModelViewSet):
    serializer_class = CourseSerializer

    def get_queryset(self):
        return Course.objects.filter(instructor__id=self.request.user.id)

    def perform_create(self, serializer):
        return serializer.save(instructor=self.request.user)
    
    
