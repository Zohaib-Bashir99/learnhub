

# Create your tests here.
def test_profile_needs_login(api_client):
    client = api_client
    response = client.get('/api/auth/me/')
    assert response.status_code == 401


def test_user_sees_own_profile(api_client,ali):
    api_client.force_authenticate(user=ali)
    response = api_client.get('/api/auth/me/')
    assert response.status_code == 200
    assert response.data['email'] == 'ali@example.com'
    