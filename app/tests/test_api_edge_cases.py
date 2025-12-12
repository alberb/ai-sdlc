import pytest

AUTH_HEADER = {'Authorization': 'Bearer secret-token'}

def test_create_long_name(client):
    long_name = 'x' * 1000
    r = client.post('/items', json={'name': long_name}, headers=AUTH_HEADER)
    assert r.status_code == 201
    assert r.get_json()['name'] == long_name

def test_create_unicode_name(client):
    name = 'ミルク🍼'
    r = client.post('/items', json={'name': name}, headers=AUTH_HEADER)
    assert r.status_code == 201
    assert r.get_json()['name'] == name

def test_create_duplicate_names(client):
    name = 'duplicate'
    r1 = client.post('/items', json={'name': name}, headers=AUTH_HEADER)
    r2 = client.post('/items', json={'name': name}, headers=AUTH_HEADER)
    assert r1.status_code == 201
    assert r2.status_code == 201
    assert r1.get_json()['id'] != r2.get_json()['id']

def test_empty_store_search(client):
    r = client.get('/items/search', headers=AUTH_HEADER)
    assert r.status_code == 200
    assert r.get_json() == []
