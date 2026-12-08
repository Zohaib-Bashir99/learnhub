from rest_framework import serializers
from django.shortcuts import get_object_or_404
from .models import Course, Enrollment
from typing import Optional


class CourseSerializer(serializers.ModelSerializer):
    instructor_name = serializers.SerializerMethodField(method_name='get_instructor')
    join_code = serializers.SerializerMethodField(method_name='get_join_code')
    class Meta:
        model = Course
        fields = ['id','title','description','join_code','created_at','updated_at','instructor_name']
        read_only_fields = ['id','join_code','created_at','updated_at']

    def get_instructor(self,obj) -> str:
        return obj.instructor.get_full_name()

    def get_join_code(self,obj) -> Optional[str]:
        user = self.context['request'].user
        if obj.instructor.id == user.id:
            return obj.join_code
        return None


class JoinCodeSerializer(serializers.Serializer):
    join_code = serializers.CharField(max_length=8)


    def create(self, validated_data):
        user=self.context['request'].user
        join_code = validated_data.get('join_code')
        course = get_object_or_404(Course,join_code=join_code)
        return Enrollment.objects.create(user=user,course=course)
    
    
    
    def validate_join_code(self,value):
        course = Course.objects.filter(join_code=value).first()
        user = self.context['request'].user
        if course is None:
            raise serializers.ValidationError("The join code is invalid")

        if user.id == course.instructor_id:
            raise serializers.ValidationError("You can't enroll in this course as a student because you are a instructor")

        if Enrollment.objects.filter(user=user,course=course).exists():
            raise serializers.ValidationError("You are already enrolled in this course")

        return value


class EnrollmentSerializer(serializers.ModelSerializer):
    user = serializers.SerializerMethodField(method_name='get_user_name')
    course_title = serializers.SerializerMethodField(method_name='get_course_title')
    class Meta:
        model = Enrollment
        fields = ['id','user','course_title','joined_date']

    def get_user_name(self,obj) -> str:
        return obj.user.get_full_name()

    def get_course_title(self,obj) -> str:
        return obj.course.title



class CourseMemberSerializer(serializers.ModelSerializer):
    user = serializers.SerializerMethodField(method_name='get_user_name')
    class Meta:
        model = Enrollment
        fields = ['id','user','joined_date']

    def get_user_name(self,obj) -> str:
        return obj.user.get_full_name()
