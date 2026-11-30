from django.contrib import admin
from .models import Course
# Register your models here.

@admin.register(Course)
class CourseAdmin(admin.ModelAdmin):
    list_display = ['id','title','description','join_code','created_at','updated_at','instructor']
    readonly_fields = ['join_code','created_at','updated_at']
    