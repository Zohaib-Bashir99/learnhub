from django.shortcuts import render
from rest_framework.viewsets import ModelViewSet
from rest_framework.permissions import IsAuthenticated
from django.db.models import Q
from .models import Assignment
from .serializers import AssignmentSerializer
from .permissions import IsCourseInstructor
# Create your views here.
class AssignmentViewSet(ModelViewSet):
    serializer_class = AssignmentSerializer
    def get_queryset(self):
        user = self.request.user
        return Assignment.objects.select_related('course').filter(Q(course__instructor=user)|Q(course__enrollments__user=user)).distinct()

    def get_permissions(self):
        if self.action in ['update','partial_update','destroy']:
            return [IsAuthenticated(),IsCourseInstructor()]
        return [IsAuthenticated()]
    
    