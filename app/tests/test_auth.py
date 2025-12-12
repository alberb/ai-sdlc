import pytest
from flask import Flask, jsonify
from auth import requires_auth

@pytest.fixture
def app():
    app = Flask(__name__)

    @app.route('/protected')
    @requires_auth
    def protected():
        return jsonify({'ok': True})

    return app

@pytest.fixture
def client(app):
    return app.test_client()

def test_auth_no_header(client):
    resp = client.get('/protected')
    assert resp.status_code == 401
    assert resp.is_json
    assert resp.get_json() == {'error': 'Unauthorized'}

def test_auth_wrong_token(client):
    resp = client.get('/protected', headers={'Authorization': 'Bearer wrong'})
    assert resp.status_code == 401
    assert resp.is_json
    assert resp.get_json() == {'error': 'Unauthorized'}

def test_auth_right_token(client):
    resp = client.get('/protected', headers={'Authorization': 'Bearer secret-token'})
    assert resp.status_code == 200
    assert resp.is_json
    assert resp.get_json() == {'ok': True}
