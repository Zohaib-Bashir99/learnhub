from django.shortcuts import render
from rest_framework.decorators import action
from rest_framework.response import Response
from rest_framework import status
from rest_framework.viewsets import GenericViewSet, ModelViewSet
from rest_framework.permissions import IsAuthenticated
from rest_framework.mixins import ListModelMixin,RetrieveModelMixin,CreateModelMixin
from django.db.models import Q
from .models import Assignment, Submission
from .serializers import AssignmentSerializer, GradeSerializer, SubmissionSerializer
from .permissions import IsCourseInstructor, IsSubmissionInstructor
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
    serializer_class = SubmissionSerializer
    def get_queryset(self):
        return Submission.objects.select_related('student','assignment__course').filter(Q(student=self.request.user)|Q(assignment__course__instructor=self.request.user))

    def perform_create(self, serializer):
        return serializer.save(student=self.request.user)


    @action(detail=True,
            methods=['Patch'],
            serializer_class = GradeSerializer,
            permission_classes = [IsAuthenticated,IsSubmissionInstructor])
    def grade(self,request,*args,**kwargs):
        submission = self.get_object()
        serializer = self.get_serializer(submission,data=request.data,partial=True)
        serializer.is_valid(raise_exception=True)
        serializer.save()
        return Response(serializer.data,status=status.HTTP_200_OK)

    