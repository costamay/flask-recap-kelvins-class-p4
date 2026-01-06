from flask import Flask, request, make_response
from models import db, User
from flask_migrate import Migrate
from flask_restful import Resource, Api

app = Flask(__name__)
# database configuration
app.config['SQLALCHEMY_DATABASE_URI'] = 'sqlite:///users.db'

migrate = Migrate(app, db)
db.init_app(app)

api = Api(app)

# flask restful api
class UserResource(Resource):
    def get(self):
        return make_response([user.to_dict() for user in User.query.all()], 200)
    
    def post(self):
        # getting request
        data =  request.get_json()
        # creating user object/instance
        new_user = User(username=data.get('username'), email=data.get('email'))
        # saving user to the database
        db.session.add(new_user)
        db.session.commit()

        return make_response({"Message" : "User created successfully"}, 201)

api.add_resource(UserResource, '/users')

class UserResourceById(Resource):
    def get(self, id):
        user = User.query.get(id)
        if not user:
            return make_response({"message" : "User not found"})
        return make_response(user.to_dict(), 200)

    def patch(self, id):
        pass
    def delete(self, id):
        pass
api.add_resource(UserResourceById, '/users/<int:id>')





# @app.route('/')
# def index():
#     return f'<h1>Flask Recap</h1>'



if __name__ == "__main__":
    app.run(port=5500, debug=True)