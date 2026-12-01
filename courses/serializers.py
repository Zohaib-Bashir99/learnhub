from rest_framework import serializers
from .models import Course
from django.contrib.auth.models import AbstractUser



class CourseSerializer(serializers.ModelSerializer):
    instructor = serializers.SerializerMethodField(method_name='get_instructor')
    class Meta:
        model = Course
        fields = ['id','title','description','join_code','created_at','updated_at','instructor']


    def get_instructor(self,obj):
        return obj.instructor.get_full_name()
        