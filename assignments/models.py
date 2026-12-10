from django.db import models
from django.core.validators import (MinValueValidator,
                                    MaxValueValidator)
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