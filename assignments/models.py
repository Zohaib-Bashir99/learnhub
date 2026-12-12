from django.db import models
from django.core.validators import (MinValueValidator,
                                    FileExtensionValidator) 
from django.conf import settings
from django.core.exceptions import ValidationError
from courses.models import Course
from uuid import uuid4
from decimal import Decimal
# Create your models here.
class Assignment(models.Model):
    id = models.UUIDField(default=uuid4,primary_key=True,editable=False)
    course = models.ForeignKey(Course,on_delete=models.CASCADE,related_name='assignments')
    title = models.CharField(max_length=100)
    description = models.TextField()
    due_date = models.DateTimeField()
    maximum_marks = models.DecimalField(max_digits=5,decimal_places=2,validators=[MinValueValidator(Decimal('0.01'))])
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)


    def __str__(self):
        return self.title

    class Meta:
        ordering = ['-created_at']


def validate_file_size(file):
    if file.size > 5 * 1024 * 1024:
        raise ValidationError('File too large (maximum 5 MB)')


class Submission(models.Model):
    id = models.UUIDField(default=uuid4,primary_key=True,editable=False)
    assignment = models.ForeignKey(Assignment,on_delete=models.CASCADE,related_name='submissions')
    student = models.ForeignKey(settings.AUTH_USER_MODEL,on_delete=models.CASCADE,related_name='submissions')
    file = models.FileField(upload_to='submissions',validators=[FileExtensionValidator(allowed_extensions=['pdf','docx']),validate_file_size])
    submitted_at = models.DateTimeField(auto_now_add=True)
    marks = models.DecimalField(max_digits=5,decimal_places=2,validators=[MinValueValidator(Decimal('0.00'))],null=True,blank=True)
    graded_at = models.DateTimeField(null=True,blank=True)
    feedback = models.TextField(blank=True)

    def __str__(self):
        return f'{self.student} {self.assignment.title}'



    class Meta:
        constraints = [models.UniqueConstraint(
                    fields=['assignment','student'],
                    name="unique_assignment_student",
                )]
        ordering = ['-submitted_at']