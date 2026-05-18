from flask import Blueprint, request, jsonify

from database.mongodb_connection import db

auth_bp = Blueprint(
    'auth_bp',
    __name__
)

@auth_bp.route('/signup', methods=['POST'])

def signup():

    data = request.get_json()

    user = {

        'name': data['name'],
        'email': data['email'],
        'password': data['password']
    }

    db.users.insert_one(user)

    return jsonify({

        'message': 'Signup Successful'
    })

@auth_bp.route('/login', methods=['POST'])

def login():

    data = request.get_json()

    user = db.users.find_one({

        'email': data['email'],
        'password': data['password']
    })

    if user:

        return jsonify({

            'message': 'Login Successful'
        })

    return jsonify({

        'message': 'Invalid Credentials'
    })