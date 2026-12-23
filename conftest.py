import pytest
from rest_framework.test import APIClient
from accounts.models import CustomUser

@pytest.fixture
def api_client():
    return APIClient()

@pytest.fixture
def ali(db):
    return CustomUser.objects.create_user(
        email='ali@example.com', password='pass12345', first_name='Ali', last_name='Khan')