from django.utils import timezone
from rest_framework import serializers
from .models import Assignment, Submission
from courses.models import Course, Enrollment


class AssignmentSerializer(serializers.ModelSerializer):
    class Meta:
        model = Assignment
        fields = ['id','course','title','description','due_date','maximum_marks','created_at','updated_at']
        read_only_fields = ['id','created_at','updated_at']

    def validate_course(self,value):
        user = self.context['request'].user
        course = value
        if course.instructor_id != user.id:
            raise serializers.ValidationError('You cant create this assignment because you are not instructor')

        return value
            

class SubmissionSerializer(serializers.ModelSerializer):
    student = serializers.SerializerMethodField('get_student_name')
    is_late = serializers.SerializerMethodField('get_is_late')
    class Meta:
        model = Submission
        fields = ['id','student','file','assignment','submitted_at','marks','graded_at','feedback','is_late']
        read_only_fields = ['id','submitted_at','marks','graded_at','feedback']


    def get_student_name(self,obj) -> str:
        return obj.student.get_full_name()


    def get_is_late(self,obj) -> bool:
        if obj.submitted_at >= obj.assignment.due_date:
            return True
        return False

    def validate_assignment(self,value):
        user = self.context['request'].user
        course = value.course

        if not Enrollment.objects.filter(user=user,course=course).exists():
            raise serializers.ValidationError('You are not enrolled in this course')

        if Submission.objects.filter(student=user,assignment=value).exists():
            raise serializers.ValidationError('You have already submit your assignment')

        return value



class GradeSerializer(serializers.ModelSerializer):
    student = serializers.SerializerMethodField('get_student_name')
    is_late = serializers.SerializerMethodField('get_is_late')
    class Meta:
        model = Submission
        fields = ['id','student','file','assignment','submitted_at','marks','graded_at','feedback','is_late']
        read_only_fields = ['id','submitted_at','file','assignment','graded_at']

        extra_kwargs = {'marks':{'allow_null':False}}


    def get_student_name(self,obj) -> str:
        return obj.student.get_full_name()

    def get_is_late(self,obj) -> bool:
            if obj.submitted_at > obj.assignment.due_date:
                return True
            return False

    def validate_marks(self,value):
        total_marks = self.instance.assignment.maximum_marks
        if total_marks is None or total_marks < value:
            raise serializers.ValidationError(f"The marks should be less than or equal to {total_marks} ")

        return value

    def update(self, instance, validated_data):
        if 'marks' in validated_data: 
            validated_data['graded_at'] = timezone.now()
        return super().update(instance, validated_data)



class SubmissionUpdateSerializer(serializers.ModelSerializer):
    class Meta:
        model = Submission
        fields = ['id','file','submitted_at']
        read_only_fields = ['id','submitted_at']

    def validate(self, attrs):
        if self.instance.graded_at is not None:
            raise serializers.ValidationError("A graded Submission can't be changed")

        return attrs

    def update(self, instance, validated_data):
        if 'file' not in validated_data:
            return instance
        old_file = instance.file.name
        validated_data['submitted_at'] = timezone.now()
        instance = super().update(instance,validated_data)
        instance.file.storage.delete(old_file)
        return instance

    