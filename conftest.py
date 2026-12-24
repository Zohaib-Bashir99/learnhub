import pytest
from rest_framework.test import APIClient
from accounts.models import CustomUser
from courses.models import Course,Enrollment

@pytest.fixture
def api_client():
    return APIClient()

@pytest.fixture
def ali(db):
    return CustomUser.objects.create_user(
        email='ali@example.com', password='pass12345', first_name='Ali', last_name='Khan')


@pytest.fixture
def zara(db):
        return CustomUser.objects.create_user(
        email='zara@example.com', password='pass12345', first_name='Zara', last_name='Khan')

@pytest.fixture
def sara(db):
        return CustomUser.objects.create_user(
        email='sara@example.com', password='pass12345', first_name='Sara', last_name='Khan')

@pytest.fixture
def omar(db):
        return CustomUser.objects.create_user(
        email='omar@example.com', password='pass12345', first_name='omar', last_name='raza')


@pytest.fixture
def course_c1(zara):
      return Course.objects.create(title='Web Development', instructor=zara)


@pytest.fixture
def course_c2(sara):
      return Course.objects.create(title='DataBases', instructor=sara)


@pytest.fixture
def enrolled(ali,sara,course_c1,course_c2):
      Enrollment.objects.create(user=ali,course=course_c1)
      Enrollment.objects.create(user=sara,course=course_c2)
      Enrollment.objects.create(user=ali,course=course_c2)


@pytest.fixture(autouse=True)
def fast_passwords(settings):
    settings.PASSWORD_HASHERS = ['django.contrib.auth.hashers.MD5PasswordHasher']