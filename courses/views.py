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
from rest_framework.views import APIView
from rest_framework.viewsets import GenericViewSet
from rest_framework.decorators import action
from django.db.models import Q
from .models import Course,Enrollment
from .serializers import CourseMemberSerializer, CourseSerializer,JoinCodeSerializer,EnrollmentSerializer
from .permissions import IsCourseInstructor
# Create your views here.

class CourseViewSet(ModelViewSet):
    serializer_class = CourseSerializer
    # permission_classes = [IsAuthenticated]

    def get_queryset(self):
        return Course.objects.select_related('instructor').filter(Q(instructor__id=self.request.user.id)|Q(enrollments__user=self.request.user.id)).distinct()

    def perform_create(self, serializer):
        return serializer.save(instructor=self.request.user)

    @action(detail=True,methods=['GET'],serializer_class=CourseMemberSerializer)
    def students(self,request,pk=None):
        course = self.get_object()
        enrollment = course.enrollments.select_related('user')
        serializer = self.get_serializer(enrollment,many=True)
        return Response(serializer.data,status=status.HTTP_200_OK)
        




    def get_permissions(self):
        if self.action in ['update','partial_update','destroy']:
            permission_classes = [IsAuthenticated,IsCourseInstructor]
        else:
            permission_classes = [IsAuthenticated]
        return [permission() for permission in permission_classes]




class EnrollmentApiView(ListModelMixin,CreateModelMixin,DestroyModelMixin,GenericViewSet):
    queryset = Enrollment.objects.none()
    permission_classes = [IsAuthenticated]

    def get_queryset(self):
        if self.action == 'list':
            return Enrollment.objects.select_related('course','user').filter(user=self.request.user)
        return Enrollment.objects.select_related('course','user').filter(Q(user=self.request.user)|Q(course__instructor=self.request.user))

    def get_serializer_class(self):
        if self.action == 'create':
            return JoinCodeSerializer
        return EnrollmentSerializer

    def create(self, request, *args, **kwargs):
        serializer = self.get_serializer(data=request.data)
        serializer.is_valid(raise_exception=True)
        enrollment = serializer.save()
        serializer = EnrollmentSerializer(enrollment,context={'request':request})
        return Response(serializer.data,status=status.HTTP_201_CREATED)


    
   

    
    
