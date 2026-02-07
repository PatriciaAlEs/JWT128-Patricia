"""
This module takes care of starting the API Server, Loading the DB and Adding the endpoints
"""
from flask import Flask, request, jsonify, url_for, Blueprint
from api.models import db, User
from api.utils import generate_sitemap, APIException
from flask_cors import CORS
from sqlalchemy import select

from flask_jwt_extended import create_access_token
from flask_jwt_extended import get_jwt_identity
from flask_jwt_extended import jwt_required
from flask_jwt_extended import JWTManager

api = Blueprint('api', __name__)

# Allow CORS requests to this API
CORS(api)



@api.route('/hello', methods=['POST', 'GET'])
def handle_hello():
    response_body = {
        "message": "Hello! I'm a message that came from the backend, check the network tab on the google inspector and you will see the GET request"
    }
    return jsonify(response_body), 200


@api.route('/register', methods=['POST'])
def register():
    data = request.get_json()
    email = data.get('email')
    password = data.get('password')

    if not email or not data.get('password'):
        return jsonify({'error': 'Are fields required for register'}), 400
    
    existing_user = db.session.execute(select(User).where(User.email == email)).scalar_one_or_none()
    if existing_user:
        return jsonify({'error': 'User with this eamil already exists'}), 400
    
    new_user = User(email = email)
    new_user.create_password_hash(password)
    db.session.add(new_user)
    db.session.commit()

    return jsonify({'msg':'User created successfully'}), 201


@api.route("/login", methods=["POST"])
def login():
    data = request.get_json()
    email = data.get('email')
    password = data.get('password')

    if not email or not password:
        return jsonify({'error': 'Are fields required for login'}), 400
    
    user = db.session.execute(select(User).where(User.email == email)).scalar_one_or_none()
    if user is None:
        return jsonify({'error': 'Invalid user or password'}), 400
    
    if user.check_password(password):
        access_token = create_access_token(identity=str(user.id))
        
        return jsonify({'msg': 'Login succesfully!', 'token': access_token}), 200
    else:
        return jsonify({'error': 'Invalid user or password'}), 400


@api.route("/private", methods=["GET"])
@jwt_required()
def get_private():
    # Access the identity of the current user with get_jwt_identity
    current_user = get_jwt_identity()
    user = db.session.get(User, int(current_user))
    if not user:
        return jsonify({'error': 'User not found'}), 400
    db.session.commit()
    return jsonify({'msg': 'Login succesfully!', 'user': current_user, 'email' : user.email}), 200










