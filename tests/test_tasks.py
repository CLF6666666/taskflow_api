import pytest

from app.schemas.task import TaskCreate


@pytest.mark.asyncio
async def test_create_and_list(client,auth_headers):
    task = TaskCreate(title='play ping-pong',
                      description='''Time:2:00 pm,
                                   Go to gym to play ping-pong''')
    await client.post('/api/v1/tasks',
                      headers = auth_headers,
                      json = task.model_dump())
    response = await client.get('/api/v1/tasks',
                                 headers = auth_headers)
    assert response.status_code == 200
    assert [t for t in response.json() if t["title"] == "play ping-pong"]

@pytest.mark.asyncio
async def test_update_task(client,auth_headers):
    new_task = await client.post('/api/v1/tasks',
                      headers = auth_headers,
                      json = {'title': 'play ping-pong',
                              'description': '''Time:2:00 pm,
                                   Go to gym to play ping-pong'''})
    response = await client.put(f'/api/v1/tasks/{new_task.json()['id']}',
                                headers = auth_headers,
                                json = {'completed': True})
    assert response.json()['completed'] != new_task.json()['completed']

@pytest.mark.asyncio
async def test_delete_task(client,auth_headers):
    new_task = await client.post('/api/v1/tasks',
                                headers=auth_headers,
                                json={'title': 'play ping-pong',
                                      'description': '''Time:2:00 pm,
                                        Go to gym to play ping-pong'''})
    resp = await client.delete(f'/api/v1/tasks/{new_task.json()['id']}',
                                   headers = auth_headers)
    response = await client.get(f'/api/v1/tasks/{new_task.json()["id"]}',
                                headers = auth_headers)
    assert resp.status_code == 204
    assert response.status_code == 404

@pytest.mark.asyncio
async def test_get_missing(client,auth_headers):
    new_task = await client.post('/api/v1/tasks',
                                 headers=auth_headers,
                                 json={'title': 'play ping-pong',
                                       'description': '''Time:2:00 pm,
                                          Go to gym to play ping-pong'''})
    x = new_task.json()['id'] + 1
    response = await client.get(f'/api/v1/tasks/{x}',
                                headers = auth_headers)
    assert response.status_code == 404

@pytest.mark.asyncio
async def test_requires_auth(client,auth_headers):
    response = await client.post('/api/v1/tasks',
                                 headers = {'Authorization': 'Bearer '},
                                 json={'title': 'play ping-pong',
                                       'description': '''Time:2:00 pm,
                                        Go to gym to play ping-pong'''})
    assert response.status_code == 401


@pytest.mark.asyncio
async def test_cannot_see_others(client,auth_headers):
    await client.post('/api/v1/auth/register',
                      json={'username': 'wan',
                            'email': 'wan@test.com',
                            'password': '123456'})
    token_base = await client.post('/api/v1/auth/login',
                                    data = {'username': 'wan', 'password': '123456'})
    token = token_base.json()['access_token']
    test_headers = {'Authorization': f'Bearer {token}'}
    new_task = await client.post('/api/v1/tasks',
                                headers = auth_headers,
                                json={'title': 'play ping-pong',
                                        'description': '''Time:2:00 pm,
                                                        Go to gym to play ping-pong'''})
    response = await client.get(f'/api/v1/tasks/{new_task.json()['id']}',
                                headers = test_headers)
    assert response.status_code == 404






