import pytest
AUTH_HEADER = {'Authorization': 'Bearer secret-token'}

def test_post_missing_json(client):
    r = client.post('/items', data='notjson', headers=AUTH_HEADER)
    assert r.status_code == 400 or r.status_code == 500

def test_post_missing_name_field(client):
    r = client.post('/items', json={}, headers=AUTH_HEADER)
    assert r.status_code == 400 or r.status_code == 500

def test_patch_missing_json(client):
    # Create item
    create = client.post('/items', json={'name': 'foo'}, headers=AUTH_HEADER)
    item_id = create.get_json()['id']
    r = client.patch(f'/items/{item_id}', data='notjson', headers=AUTH_HEADER)
    assert r.status_code == 400 or r.status_code == 500

def test_patch_missing_name_field(client):
    # Create item
    create = client.post('/items', json={'name': 'foo'}, headers=AUTH_HEADER)
    item_id = create.get_json()['id']
    r = client.patch(f'/items/{item_id}', json={}, headers=AUTH_HEADER)
    assert r.status_code == 200  # Should succeed, name is optional
