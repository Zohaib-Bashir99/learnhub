from django.shortcuts import render
from rest_framework.response import Response
from rest_framework.viewsets import ModelViewSet
from rest_framework import status
from rest_framework.decorators import action
from rest_framework.permissions import IsAuthenticated
from rest_framework.generics import GenericAPIView
from rest_framework.mixins import (ListModelMixin,
                                   CreateModelMixin,
                                   DestroyModelMixin)
from rest_framework.generics import ListCreateAPIView,DestroyAPIView
from django.db.models import Q
from .models import Course,Enrollment
from .serializers import CourseSerializer,JoinCodeSerializer
from .permissions import IsCourseInstructor
# Create your views here.

class CourseViewSet(ModelViewSet):
    serializer_class = CourseSerializer
    # permission_classes = [IsAuthenticated]

    def get_queryset(self):
        return Course.objects.filter(Q(instructor__id=self.request.user.id)|Q(enrollments__user=self.request.user.id)).distinct()

    def perform_create(self, serializer):
        return serializer.save(instructor=self.request.user)



    def get_permissions(self):
        if self.action in ['update','partial_update','destroy']:
            permission_classes = [IsAuthenticated,IsCourseInstructor]
        else:
            permission_classes = [IsAuthenticated]
        return [permission() for permission in permission_classes]


    
   

    
    
