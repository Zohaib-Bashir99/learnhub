from rest_framework import serializers
from .models import Course



class CourseSerializer(serializers.ModelSerializer):
    instructor_name = serializers.SerializerMethodField(method_name='get_instructor')
    class Meta:
        model = Course
        fields = ['id','title','description','join_code','created_at','updated_at','instructor_name']


    def get_instructor(self,obj):
        return obj.instructor.get_full_name()
