from rest_framework.permissions import BasePermission



class IsCourseInstructor(BasePermission):
    def has_object_permission(self, request, view, obj):
        if obj.instructor_id == request.user.id:
            return True
        return False