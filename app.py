from flask import Flask, render_template, request, jsonify
import mysql.connector
from mysql.connector import Error
import os
from dotenv import load_dotenv
from flask_cors import CORS

load_dotenv()

app = Flask(__name__)
CORS(app)

def get_db_connection():
    try:
        connection = mysql.connector.connect(
            host=os.getenv('DB_HOST', 'localhost'),
            database=os.getenv('DB_NAME', 'bloodbank_db'),
            user=os.getenv('DB_USER', 'root'),
            password=os.getenv('DB_PASSWORD', '')
        )
        return connection
    except Error as e:
        print(f"Error connecting to MySQL: {e}")
        return None

@app.route('/api/donors', methods=['GET'])
def get_donors():
    search = request.args.get('search', '')
    blood_group = request.args.get('bloodGroup', '')
    city = request.args.get('city', '')
    
    conn = get_db_connection()
    if not conn:
        return jsonify({"error": "Database connection failed"}), 500
    
    cursor = conn.cursor(dictionary=True)
    query = "SELECT * FROM donors WHERE 1=1"
    params = []
    
    if search:
        query += " AND (name LIKE %s OR city LIKE %s)"
        params.extend([f"%{search}%", f"%{search}%"])
    if blood_group:
        query += " AND blood_group = %s"
        params.append(blood_group)
    if city:
        query += " AND city LIKE %s"
        params.append(f"%{city}%")
        
    query += " ORDER BY id DESC"
    cursor.execute(query, params)
    donors = cursor.fetchall()
    cursor.close()
    conn.close()
    return jsonify(donors)

@app.route('/api/donors', methods=['POST'])
def add_donor():
    data = request.json
    conn = get_db_connection()
    cursor = conn.cursor(dictionary=True)
    query = """INSERT INTO donors (name, age, gender, blood_group, city, phone, last_donation_date) 
               VALUES (%s, %s, %s, %s, %s, %s, %s)"""
    values = (data['name'], data['age'], data['gender'], data['bloodGroup'], 
              data['city'], data['phone'], data['lastDonationDate'])
    cursor.execute(query, values)
    conn.commit()
    new_id = cursor.lastrowid
    cursor.close()
    conn.close()
    return jsonify({"id": new_id, **data}), 201

@app.route('/api/donors/<int:id>', methods=['GET'])
def get_donor(id):
    conn = get_db_connection()
    cursor = conn.cursor(dictionary=True)
    cursor.execute("SELECT * FROM donors WHERE id = %s", (id,))
    donor = cursor.fetchone()
    cursor.close()
    conn.close()
    if donor:
        return jsonify(donor)
    return jsonify({"error": "Not found"}), 404

@app.route('/api/donors/<int:id>', methods=['PUT'])
def update_donor(id):
    data = request.json
    conn = get_db_connection()
    cursor = conn.cursor()
    query = """UPDATE donors SET name=%s, age=%s, gender=%s, blood_group=%s, 
               city=%s, phone=%s, last_donation_date=%s WHERE id=%s"""
    values = (data['name'], data['age'], data['gender'], data['bloodGroup'], 
              data['city'], data['phone'], data['lastDonationDate'], id)
    cursor.execute(query, values)
    conn.commit()
    cursor.close()
    conn.close()
    return jsonify({"message": "Updated"})

@app.route('/api/donors/<int:id>', methods=['DELETE'])
def delete_donor(id):
    conn = get_db_connection()
    cursor = conn.cursor()
    cursor.execute("DELETE FROM donors WHERE id = %s", (id,))
    conn.commit()
    cursor.close()
    conn.close()
    return '', 204

@app.route('/api/stats', methods=['GET'])
def get_stats():
    conn = get_db_connection()
    cursor = conn.cursor(dictionary=True)
    cursor.execute("SELECT COUNT(*) as total FROM donors")
    total = cursor.fetchone()['total']
    
    cursor.execute("SELECT blood_group as bloodGroup, COUNT(*) as count FROM donors GROUP BY blood_group")
    dist = cursor.fetchall()
    
    cursor.close()
    conn.close()
    return jsonify({
        "totalDonors": total,
        "bloodGroupDistribution": dist
    })

@app.route('/')
def index():
    return render_template('index.html')

@app.route('/donors')
def donors_page():
    return render_template('donors.html')

@app.route('/add')
def add_page():
    return render_template('add_donor.html')

@app.route('/edit/<int:id>')
def edit_page(id):
    return render_template('edit_donor.html', donor_id=id)

if __name__ == '__main__':
    app.run(debug=True)
