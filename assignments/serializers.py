from rest_framework import serializers
from .models import Assignment
from courses.models import Course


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
            
