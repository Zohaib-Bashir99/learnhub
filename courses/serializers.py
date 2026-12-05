from rest_framework import serializers
from .models import Course



class CourseSerializer(serializers.ModelSerializer):
    instructor_name = serializers.SerializerMethodField(method_name='get_instructor')
    class Meta:
        model = Course
        fields = ['id','title','description','join_code','created_at','updated_at','instructor_name']
        read_only_fields = ['id','join_code','created_at','updated_at']

    def get_instructor(self,obj):
        return obj.instructor.get_full_name()


class JoinCodeSerializer(serializers.Serializer):
    join_code = serializers.CharField(max_length=8)
