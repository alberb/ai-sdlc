# `client` fixture and autouse reset_store fixture provided by conftest.py


def test_delete_nonexistent_returns_404(client):
    resp = client.delete('/items/999', headers={'Authorization': 'Bearer secret-token'})
    assert resp.status_code == 404
    assert resp.is_json
    assert resp.get_json() == {'error': 'Not found'}


def test_delete_existing_item_returns_204(client):
    # Create an item first
    create_resp = client.post('/items', json={'name': 'Test Delete'}, headers={'Authorization': 'Bearer secret-token'})
    assert create_resp.status_code == 201
    item = create_resp.get_json()
    item_id = item['id']

    # Delete the item
    del_resp = client.delete(f'/items/{item_id}', headers={'Authorization': 'Bearer secret-token'})
    assert del_resp.status_code == 204
    assert del_resp.get_data(as_text=True) == ''
