from django.contrib import admin
from .models import Assignment

# Register your models here.
@admin.register(Assignment)
class AssignmentAdmin(admin.ModelAdmin):
    list_display = ['id','course','title','due_date','maximum_marks']
    readonly_fields = ['created_at','updated_at']