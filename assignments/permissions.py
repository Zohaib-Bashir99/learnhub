from rest_framework import permissions

class IsCourseInstructor(permissions.BasePermission):
    def has_object_permission(self, request, view, obj):
        if request.user.id == obj.course.instructor_id:
            return True
        return False


class IsSubmissionInstructor(permissions.BasePermission):
    def has_object_permission(self, request, view, obj):
        if request.user.id == obj.assignment.course.instructor_id:
            return True 
        return False


class IsSubmissionOwner(permissions.BasePermission):
    def has_object_permission(self, request, view, obj):
        if obj.student == request.user:
            return True
        return False