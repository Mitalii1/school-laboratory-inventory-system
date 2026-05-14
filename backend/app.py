import os
from datetime import datetime, timedelta
from functools import wraps

from flask import Flask, jsonify, request
from flask_cors import CORS
import mysql.connector
import jwt

from db import get_connection

app = Flask(__name__)
CORS(app, resources={r"/api/*": {"origins": "*"}})

# Secret key for JWT (in production, use environment variable)
app.config['SECRET_KEY'] = os.getenv('JWT_SECRET_KEY', 'your-secret-key-change-in-production')

# Simple in-memory user database (3 lab users)
USERS = {
    'chemistry': {'password': 'chem123', 'lab': 'Chemistry'},
    'biology': {'password': 'bio123', 'lab': 'Biology'},
    'physics': {'password': 'phy123', 'lab': 'Physics'},
}


def token_required(f):
    """Decorator to check if valid token is provided"""
    @wraps(f)
    def decorated(*args, **kwargs):
        token = None
        if 'Authorization' in request.headers:
            auth_header = request.headers['Authorization']
            try:
                token = auth_header.split(" ")[1]
            except IndexError:
                return jsonify({'error': 'Invalid token format'}), 401

        if not token:
            return jsonify({'error': 'Token is missing'}), 401

        try:
            data = jwt.decode(token, app.config['SECRET_KEY'], algorithms=['HS256'])
            current_user = data
        except jwt.ExpiredSignatureError:
            return jsonify({'error': 'Token has expired'}), 401
        except jwt.InvalidTokenError:
            return jsonify({'error': 'Invalid token'}), 401

        return f(current_user, *args, **kwargs)

    return decorated


@app.errorhandler(mysql.connector.Error)
def handle_mysql_error(error):
    return jsonify({'error': f'Database error: {str(error)}'}), 503


@app.errorhandler(Exception)
def handle_general_error(error):
    return jsonify({'error': f'Server error: {str(error)}'}), 500


def row_to_item(row):
    return {
        'id': row['id'],
        'name': row['name'],
        'category': row['category'],
        'description': row['description'] or '',
        'quantityTotal': row['quantity_total'],
        'quantityInUse': row['quantity_in_use'],
        'unit': row['unit'],
        'cost': float(row['cost']) if row['cost'] is not None else None,
        'dateAdded': row['date_added'].isoformat() if row['date_added'] else None,
        'lab': row['lab'],
        'condition': row['condition_status'],
        'assignedTo': row['assigned_to'] or '',
        'lowStockThreshold': row['low_stock_threshold'],
        'maintenanceNotes': row['maintenance_notes'] or '',
        'isDeprecated': bool(row['is_deprecated']),
        'lastEditedAt': row['last_edited_at'].isoformat() if row['last_edited_at'] else None,
        'lastEditedBy': row['last_edited_by'] or 'Teacher',
        'usageHistory': [],
    }


def validate_payload(data):
    errors = {}

    if not str(data.get('name', '')).strip():
        errors['name'] = 'Equipment name is required.'

    quantity_total = int(data.get('quantityTotal', 0))
    quantity_in_use = int(data.get('quantityInUse', 0))
    low_stock_threshold = int(data.get('lowStockThreshold', 0))

    if quantity_total < 0:
        errors['quantityTotal'] = 'Total quantity cannot be negative.'
    if quantity_in_use < 0:
        errors['quantityInUse'] = 'In-use quantity cannot be negative.'
    if quantity_in_use > quantity_total:
        errors['quantityInUse'] = 'In-use quantity cannot exceed total quantity.'
    if low_stock_threshold < 0:
        errors['lowStockThreshold'] = 'Low stock threshold cannot be negative.'

    return errors


@app.get('/api/health')
def health_check():
    return jsonify({'status': 'ok', 'message': 'Backend is running'})


@app.post('/api/login')
def login():
    """Login endpoint for lab users"""
    data = request.get_json()
    
    if not data or not data.get('username') or not data.get('password'):
        return jsonify({'error': 'Username and password are required'}), 400

    username = data.get('username').lower()
    password = data.get('password')

    # Check credentials
    if username not in USERS or USERS[username]['password'] != password:
        return jsonify({'error': 'Invalid username or password'}), 401

    # Generate JWT token
    token = jwt.encode({
        'username': username,
        'lab': USERS[username]['lab'],
        'exp': datetime.utcnow() + timedelta(hours=24)
    }, app.config['SECRET_KEY'], algorithm='HS256')

    return jsonify({
        'token': token,
        'username': username,
        'lab': USERS[username]['lab']
    }), 200


@app.post('/api/logout')
def logout():
    """Logout endpoint"""
    return jsonify({'message': 'Logged out successfully'}), 200


@app.get('/api/equipment')
@token_required
def get_equipment_list(current_user):
    user_lab = current_user.get('lab')
    conn = get_connection()
    cursor = conn.cursor(dictionary=True)
    cursor.execute('SELECT * FROM equipment WHERE lab = %s ORDER BY id DESC', (user_lab,))
    rows = cursor.fetchall()
    cursor.close()
    conn.close()

    items = [row_to_item(row) for row in rows]
    return jsonify(items)


@app.get('/api/equipment/<int:item_id>')
@token_required
def get_equipment(current_user, item_id):
    user_lab = current_user.get('lab')
    conn = get_connection()
    cursor = conn.cursor(dictionary=True)
    cursor.execute('SELECT * FROM equipment WHERE id = %s', (item_id,))
    row = cursor.fetchone()
    cursor.close()
    conn.close()

    if not row or row.get('lab') != user_lab:
        return jsonify({'error': 'Equipment not found'}), 404

    return jsonify(row_to_item(row))


@app.post('/api/equipment')
@token_required
def create_equipment(current_user):
    data = request.get_json(force=True)
    errors = validate_payload(data)
    if errors:
        return jsonify({'errors': errors}), 400

    now = datetime.now()
    user_lab = current_user.get('lab')

    conn = get_connection()
    cursor = conn.cursor(dictionary=True)
    cursor.execute(
        '''
        INSERT INTO equipment
        (name, category, description, quantity_total, quantity_in_use, unit, cost, date_added,
         lab, condition_status, assigned_to, low_stock_threshold, maintenance_notes,
         is_deprecated, last_edited_at, last_edited_by)
        VALUES (%s, %s, %s, %s, %s, %s, %s, %s, %s, %s, %s, %s, %s, %s, %s, %s)
        ''',
        (
            str(data.get('name', '')).strip(),
            data.get('category', 'Apparatus'),
            str(data.get('description', '')).strip(),
            int(data.get('quantityTotal', 0)),
            int(data.get('quantityInUse', 0)),
            data.get('unit', 'pieces'),
            data.get('cost', None),
            now,
            user_lab,
            data.get('condition', 'New'),
            str(data.get('assignedTo', '')).strip(),
            int(data.get('lowStockThreshold', 2)),
            str(data.get('maintenanceNotes', '')).strip(),
            1 if bool(data.get('isDeprecated', False)) else 0,
            now,
            str(data.get('editor', 'Teacher')).strip() or 'Teacher',
        ),
    )
    new_id = cursor.lastrowid
    conn.commit()

    cursor.execute('SELECT * FROM equipment WHERE id = %s', (new_id,))
    created = cursor.fetchone()

    cursor.close()
    conn.close()

    return jsonify(row_to_item(created)), 201


@app.put('/api/equipment/<int:item_id>')
@token_required
def update_equipment(current_user, item_id):
    data = request.get_json(force=True)
    errors = validate_payload(data)
    if errors:
        return jsonify({'errors': errors}), 400

    now = datetime.now()
    user_lab = current_user.get('lab')

    conn = get_connection()
    cursor = conn.cursor(dictionary=True)

    cursor.execute('SELECT id, lab FROM equipment WHERE id = %s', (item_id,))
    existing = cursor.fetchone()
    if not existing or existing.get('lab') != user_lab:
        cursor.close()
        conn.close()
        return jsonify({'error': 'Equipment not found'}), 404

    cursor.execute(
        '''
        UPDATE equipment
        SET name=%s, category=%s, description=%s, quantity_total=%s, quantity_in_use=%s,
            unit=%s, cost=%s, lab=%s, condition_status=%s, assigned_to=%s,
            low_stock_threshold=%s, maintenance_notes=%s, is_deprecated=%s,
            last_edited_at=%s, last_edited_by=%s
        WHERE id=%s
        ''',
        (
            str(data.get('name', '')).strip(),
            data.get('category', 'Apparatus'),
            str(data.get('description', '')).strip(),
            int(data.get('quantityTotal', 0)),
            int(data.get('quantityInUse', 0)),
            data.get('unit', 'pieces'),
            data.get('cost', None),
            user_lab,
            data.get('condition', 'New'),
            str(data.get('assignedTo', '')).strip(),
            int(data.get('lowStockThreshold', 2)),
            str(data.get('maintenanceNotes', '')).strip(),
            1 if bool(data.get('isDeprecated', False)) else 0,
            now,
            str(data.get('editor', 'Teacher')).strip() or 'Teacher',
            item_id,
        ),
    )
    conn.commit()

    cursor.execute('SELECT * FROM equipment WHERE id = %s', (item_id,))
    updated = cursor.fetchone()

    cursor.close()
    conn.close()

    return jsonify(row_to_item(updated))


@app.delete('/api/equipment/<int:item_id>')
@token_required
def delete_equipment(current_user, item_id):
    user_lab = current_user.get('lab')
    conn = get_connection()
    cursor = conn.cursor()
    cursor.execute('DELETE FROM equipment WHERE id = %s AND lab = %s', (item_id, user_lab))
    conn.commit()
    deleted = cursor.rowcount
    cursor.close()
    conn.close()

    if deleted == 0:
        return jsonify({'error': 'Equipment not found'}), 404

    return jsonify({'message': 'Equipment deleted'})


if __name__ == '__main__':
    port = int(os.getenv('FLASK_PORT', '5000'))
    app.run(host='0.0.0.0', port=port, debug=True)

