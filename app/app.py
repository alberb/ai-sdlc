from flask import Flask, request, jsonify
from auth import requires_auth
from datastore import DataStore

app = Flask(__name__)
app.config["PROPAGATE_EXCEPTIONS"] = False 
store = DataStore()

@app.route('/items', methods=['GET'])
@requires_auth
def list_items():
    return jsonify(store.get_all()), 200

@app.route('/items', methods=['POST'])
@requires_auth
def create_item():
    data = request.get_json()
    item = store.create(data['name'])
    return jsonify(item), 201

@app.route('/items/<int:item_id>', methods=['PATCH'])
@requires_auth
def update_item(item_id):
    data = request.get_json()
    item = store.update(item_id, data.get('name'))
    return jsonify(item), 200

@app.route('/items/<int:item_id>', methods=['DELETE'])
@requires_auth
def delete_item(item_id):
    try:
        store.delete(item_id)
    except KeyError:
        return jsonify({"error": "Not found"}), 404
    return '', 204

@app.route('/items/count', methods=['GET'])
@requires_auth
def count_items():
    return jsonify({"count": len(store._items)}), 200

@app.route('/items/search', methods=['GET'])
@requires_auth
def search_items():
    q = (request.args.get('q') or '').strip()
    return jsonify(store.search(q)), 200

if __name__ == '__main__':
    app.run(debug=True)
