from flask import Flask, jsonify, request

app = Flask(__name__)

user = [
    {"id": 1, "name": "John Doe"},
    {"id": 2, "name": "Jane Smith"}
]

@app.route('/')
def home():
    return jsonify({"message": "hello world"})

@app.route('/all-user', methods=['GET'])
def get_user():
    return jsonify(user)

@app.route('/add-user', methods=['POST'])
def add_user():
    new_user = request.get_json()
    new_user_id = new_user.get('id')

    if any(u['id'] == new_user_id for u in user):
        return jsonify({"error": "User already exists"}), 400

    user.append(new_user)
    return jsonify({"message": "User added successfully", "user": new_user}), 201

@app.route('/update-user/<int:user_id>', methods=['PUT'])
def update_user(user_id):
    updated_data = request.get_json()
    for u in user:
        if u['id'] == user_id:
            u.update(updated_data)
            return jsonify({"message": "User updated successfully", "user": u})
    return jsonify({"error": "User not found"}), 404

@app.route('/delete-user/<int:user_id>', methods = ['DELETE'])
def delete_user(user_id):
    if user_id not in user:
        return jsonify({"error": "User not found"}), 404
    
    del user[user_id]
    return jsonify({"message": "User deleted successfully"}), 204

if __name__ == '__main__':
    app.run(debug=True)
