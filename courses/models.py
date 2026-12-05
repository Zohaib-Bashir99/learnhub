from django.db import models
import uuid
from .utils import generate_join_code
from django.conf import settings

# Create your models here.

class Course(models.Model):
    id = models.UUIDField(primary_key=True,default=uuid.uuid4,editable=False)
    title = models.CharField(max_length=100)
    description = models.TextField(blank=True)
    join_code = models.CharField(max_length=8,default=generate_join_code,unique=True,editable=False)
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)
    instructor = models.ForeignKey(settings.AUTH_USER_MODEL,on_delete=models.PROTECT,related_name='courses_taught')


    def __str__(self):
        return self.title


    class Meta:
        ordering = ['-created_at']



class Enrollment(models.Model):
    id = models.UUIDField(primary_key=True,default=uuid.uuid4,editable=False)
    user = models.ForeignKey(settings.AUTH_USER_MODEL,on_delete=models.CASCADE,related_name='enrollments')
    course = models.ForeignKey(Course,on_delete=models.CASCADE,related_name='enrollments')
    joined_date = models.DateField(auto_now_add=True)

    class Meta:
        constraints = [models.UniqueConstraint(
            fields=['user','course'],
            name="unique_user_course",
        )]