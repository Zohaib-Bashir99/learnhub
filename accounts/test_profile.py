import pytest
from rest_framework.test import APIClient
from .models import CustomUser

# Create your tests here.
def test_profile_needs_login():
    client = APIClient()
    response = client.get('/api/auth/me/')
    assert response.status_code == 401

@pytest.mark.django_db
def test_user_sees_own_profile():
    user = CustomUser.objects.create_user(
        email='ali@example.com', password='pass12345', first_name='Ali', last_name='Khan'
    )
    client = APIClient()
    client.force_authenticate(user=user)
    response = client.get('/api/auth/me/')
    assert response.status_code == 200
    assert response.data['email'] == 'ali@example.com'
    