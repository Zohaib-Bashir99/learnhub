from django.shortcuts import render
from rest_framework.viewsets import GenericViewSet, ModelViewSet
from rest_framework.permissions import IsAuthenticated
from rest_framework.mixins import ListModelMixin,RetrieveModelMixin,CreateModelMixin
from django.db.models import Q
from .models import Assignment, Submission
from .serializers import AssignmentSerializer, SubmissionSerializer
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
    



class SubmissionViewSet(ListModelMixin,RetrieveModelMixin,CreateModelMixin,GenericViewSet):
    def get_queryset(self):
        return Submission.objects.select_related('student','assignment').filter(Q(student=self.request.user)|Q(assignment__course__instructor=self.request.user))

    def get_serializer_class(self):
        return SubmissionSerializer

    def perform_create(self, serializer):
        return serializer.save(student=self.request.user)
    