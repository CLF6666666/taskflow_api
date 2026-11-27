import pytest


@pytest.mark.asyncio
async def test_health(client):
    resp = await client.get('/health')
    assert resp.status_code == 200


@pytest.mark.asyncio
async def test_register_success(client):
    response = await client.post('/api/v1/auth/register',
                            json = {'username': 'wan',
                                    'email': 'wan@test.com',
                                    'password': '123456'})
    assert response.status_code == 201
    assert response.json()["username"] == "wan"
    assert "hashed_password" not in response.json()


@pytest.mark.asyncio
async def test_register_duplicate(client):
    await client.post('/api/v1/auth/register',
                      json={'username': 'chen',
                            'email': 'chen@test.com',
                            'password': '123456'})
    response = await client.post('/api/v1/auth/register',
                                 json = {'username': 'chen',
                                         'email': 'chen@test.com',
                                         'password': '123456'})
    assert response.status_code == 400


@pytest.mark.asyncio
async def test_login_success(client):
    await client.post('/api/v1/auth/register',
                      json={'username': 'chen',
                            'email': 'chen@test.com',
                            'password': '123456'})
    response = await client.post('/api/v1/auth/login',
                                 data = {'username': 'chen', 'password': '123456'})
    assert response.status_code == 200
    assert response.json()["access_token"]
    assert response.json()["token_type"] == "bearer"


@pytest.mark.asyncio
async def test_login_wrong_password(client):
    await client.post('/api/v1/auth/register',
                      json={'username': 'chen',
                            'email': 'chen@test.com',
                            'password': '123456'})
    response = await client.post('/api/v1/auth/login',
                                 data = {'username': 'chen', 'password': '123'})
    assert response.status_code == 401

@pytest.mark.asyncio
async def test_invalid_email(client):
    response = await client.post('/api/v1/auth/register',
                                 json = {'username': 'wan',
                                         'email': 'isiu',
                                         'password': '123456'})
    assert response.status_code == 422

