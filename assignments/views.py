from django.shortcuts import render
from rest_framework.decorators import action
from rest_framework.validators import ValidationError
from rest_framework.response import Response
from rest_framework import status
from rest_framework.viewsets import GenericViewSet, ModelViewSet
from rest_framework.permissions import IsAuthenticated
from rest_framework.mixins import DestroyModelMixin, ListModelMixin,RetrieveModelMixin,CreateModelMixin, UpdateModelMixin
from rest_framework.parsers import MultiPartParser, FormParser, JSONParser
from django.db.models import Q
from django.http import FileResponse, Http404
import os
from .models import Assignment, Submission
from .serializers import AssignmentSerializer, GradeSerializer, SubmissionSerializer, SubmissionUpdateSerializer
from .permissions import IsCourseInstructor, IsSubmissionInstructor, IsSubmissionOwner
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
    



class SubmissionViewSet(ModelViewSet):
    serializer_class = SubmissionSerializer
    http_method_names=['get', 'post', 'patch', 'delete', 'head', 'options']
    parser_classes = [MultiPartParser, FormParser]


    def get_serializer_class(self):
        if self.action == 'partial_update':
            return SubmissionUpdateSerializer
        return super().get_serializer_class()

    
    def get_queryset(self):
        return Submission.objects.select_related('student','assignment__course').filter(Q(student=self.request.user)|Q(assignment__course__instructor=self.request.user))

    def perform_create(self, serializer):
        return serializer.save(student=self.request.user)

    def get_permissions(self):
        if self.action in ('partial_update', 'destroy'):
            return [IsAuthenticated(), IsSubmissionOwner()]
        return super().get_permissions() 

    def perform_destroy(self, instance):
        if instance.graded_at is not None:
            raise ValidationError("You can't delete graded submission")
        old_file = instance.file.name
        instance.delete()
        instance.file.storage.delete(old_file)


    @action(detail=True,
            methods=['Patch'],
            serializer_class = GradeSerializer,
            permission_classes = [IsAuthenticated,IsSubmissionInstructor],
            parser_classes=[JSONParser])
    def grade(self,request,*args,**kwargs):
        submission = self.get_object()
        serializer = self.get_serializer(submission,data=request.data,partial=True)
        serializer.is_valid(raise_exception=True)
        serializer.save()
        return Response(serializer.data,status=status.HTTP_200_OK)


    @action(detail=True, methods=['get'])
    def download(self, request, pk=None):
        doc = self.get_object()                                  
        try:
            handle = doc.file.open('rb')                         
        except FileNotFoundError:
            raise Http404('The file is missing.')                
        return FileResponse(handle, as_attachment=True, filename=os.path.basename(doc.file.name))


    

    

    