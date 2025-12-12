# pytest provides `client` fixture from conftest.py


AUTH_HEADER = {'Authorization': 'Bearer secret-token'}
INVALID_AUTH_HEADER = {'Authorization': 'Bearer wrong-token'}


def test_auth_fails_without_token(client):
    r = client.get('/items')
    assert r.status_code == 401
    assert r.is_json
    assert r.get_json() == {'error': 'Unauthorized'}

    r = client.post('/items', json={'name': 'X'})
    assert r.status_code == 401

    r = client.patch('/items/1', json={'name': 'X'})
    assert r.status_code == 401

    r = client.delete('/items/1')
    assert r.status_code == 401

    r = client.get('/items/count')
    assert r.status_code == 401

    r = client.get('/items/search?q=milk')
    assert r.status_code == 401


def test_auth_fails_with_invalid_token(client):
    r = client.get('/items', headers=INVALID_AUTH_HEADER)
    assert r.status_code == 401
    assert r.is_json
    assert r.get_json() == {'error': 'Unauthorized'}


def test_create_item_and_list_and_count(client):
    # Ensure empty to start
    resp = client.get('/items', headers=AUTH_HEADER)
    assert resp.status_code == 200
    assert resp.get_json() == []

    # Create two items
    r1 = client.post('/items', json={'name': 'A'}, headers=AUTH_HEADER)
    assert r1.status_code == 201
    i1 = r1.get_json()
    assert i1['name'] == 'A'

    r2 = client.post('/items', json={'name': 'B'}, headers=AUTH_HEADER)
    assert r2.status_code == 201

    # List items
    r = client.get('/items', headers=AUTH_HEADER)
    assert r.status_code == 200
    items = r.get_json()
    assert len(items) == 2

    # Count endpoint
    r = client.get('/items/count', headers=AUTH_HEADER)
    assert r.status_code == 200
    assert r.get_json() == {'count': 2}


def test_update_endpoint(client):
    r = client.post('/items', json={'name': 'Old'}, headers=AUTH_HEADER)
    assert r.status_code == 201
    item = r.get_json()
    item_id = item['id']

    # Update
    r = client.patch(f'/items/{item_id}', json={'name': 'New'}, headers=AUTH_HEADER)
    assert r.status_code == 200
    updated = r.get_json()
    assert updated['name'] == 'New'


def test_search_endpoint_returns_all_for_empty_q(client):
    client.post('/items', json={'name': 'Milk'}, headers=AUTH_HEADER)
    client.post('/items', json={'name': 'Bread'}, headers=AUTH_HEADER)
    r = client.get('/items/search', headers=AUTH_HEADER)
    assert r.status_code == 200
    items = r.get_json()
    assert len(items) == 2


def test_search_endpoint_filters_case_insensitive(client):
    client.post('/items', json={'name': 'Almond Milk'}, headers=AUTH_HEADER)
    client.post('/items', json={'name': 'Apple'}, headers=AUTH_HEADER)
    r = client.get('/items/search?q=milk', headers=AUTH_HEADER)
    assert r.status_code == 200
    items = r.get_json()
    assert len(items) == 1
    assert items[0]['name'] == 'Almond Milk'


def test_delete_nonexistent_returns_404_and_delete_existing(client):
    # Delete nonexistent
    r = client.delete('/items/999', headers=AUTH_HEADER)
    assert r.status_code == 404

    # Create then delete
    create_resp = client.post('/items', json={'name': 'Test Delete'}, headers=AUTH_HEADER)
    assert create_resp.status_code == 201
    item = create_resp.get_json()
    item_id = item['id']

    del_resp = client.delete(f'/items/{item_id}', headers=AUTH_HEADER)
    assert del_resp.status_code == 204


def test_create_missing_name_produces_server_error(client):
    # Behavior: create() will raise ValueError for empty name, which will bubble up
    r = client.post('/items', json={'name': ''}, headers=AUTH_HEADER)
    # Expect 500 because there's no error handling in app for create error
    assert r.status_code == 500
