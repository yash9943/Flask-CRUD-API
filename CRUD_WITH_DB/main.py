from flask import Flask, jsonify, request
import mysql.connector

app = Flask(__name__)

conn = mysql.connector.connect(
    host="localhost", 
    user="root", 
    password="Yash@1417@", 
    database="db_flask_api"
)

cursor = conn.cursor(dictionary=True)

# try:
cursor.execute("""
CREATE TABLE IF NOT EXISTS users (
    id INT PRIMARY KEY AUTO_INCREMENT,
    name VARCHAR(100),
    email VARCHAR(100)
)
""")
conn.commit()
    # print("Table 'users' created successfully.")
# except mysql.connector.Error as err:
    # print(f"Error: {err}")
    
@app.route('/')
def home():
    return "Welcome to the Flask MySQL API!"

@app.route('/users', methods=['GET'])
def get_users():
    cursor.execute("SELECT * FROM users")
    users = cursor.fetchall()
    return jsonify(users)

@app.route('/users/<int:user_id>', methods=['GET'])
def get_single_user(user_id):
    cursor.execute("SELECT * FROM users WHERE id = %s", (user_id,))
    user = cursor.fetchone()
    if user:
        return jsonify(user)
    else:
        return jsonify({"error": "User not found"}), 404

@app.route('/add-users/', methods=['POST'])
def add_user():
    data = request.get_json()
    name = data.get('name')
    email = data.get('email')
    
    try:
        cursor.execute("INSERT INTO users (name, email) VALUES (%s, %s)", (name, email))
        conn.commit()
        return jsonify({"message": "User added successfully!"}), 201
    except mysql.connector.Error as err:
        return jsonify({"error": str(err)}), 500
    
@app.route('/update-user/<int:user_id>', methods=['PUT'])
def update_user(user_id):
    data = request.get_json()
    name = data.get('name')
    email = data.get('email')
    try:
        cursor.execute("update users set name = %s, email = %s where id = %s", (name,email,user_id))
        conn.commit()
        return jsonify({"message": "User updated successfully!"})
    except mysql.connector.Error as err:
        return jsonify({"error": str(err)}), 500
    
@app.route('/delete-user/<int:user_id>', methods=['DELETE'])
def delete_user(user_id):
    try:
        cursor.execute("delete from users where id = %s", (user_id,))
        conn.commit()
        return jsonify({"message": "User deleted successfully!"})
    except mysql.connector.Error as err:
        return jsonify({"error": str(err)}), 500

if __name__ == "__main__":
    app.run(debug=True)