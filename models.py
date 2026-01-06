from flask_sqlalchemy import SQLAlchemy
from sqlalchemy_serializer import SerializerMixin

db = SQLAlchemy()

# models

class User(db.Model, SerializerMixin):
    __tablename__ = 'users'

    serialize_rules = ('-posts.user',)

    id = db.Column(db.Integer, primary_key=True)
    username = db.Column(db.String, unique=True, nullable=False)
    email = db.Column(db.String, unique=True, nullable=False)

    posts = db.relationship('Post', back_populates='user')

class Post(db.Model, SerializerMixin):
    __tablename__ = 'posts'

    

    id = db.Column(db.Integer, primary_key=True)
    title = db.Column(db.String, nullable=False)
    description = db.Column(db.String)

    # relationship with users
    user_id = db.Column(db.Integer, db.ForeignKey('users.id'))

    user  = db.relationship('User', back_populates='posts' )
    