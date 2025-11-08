from flask import Flask, request, jsonify, make_response
from flask_migrate import Migrate
from models import db, Camper, Activity, Signup
import os

app = Flask(__name__)
app.config['SQLALCHEMY_DATABASE_URI'] = 'sqlite:///app.db'
app.config['SQLALCHEMY_TRACK_MODIFICATIONS'] = False

migrate = Migrate(app, db)
db.init_app(app)

@app.route('/')
def home():
    return '<h1>Camping Fun API</h1>'

@app.route('/campers', methods=['GET'])
def get_campers():
    campers = Camper.query.all()
    return jsonify([camper.to_dict() for camper in campers])

@app.route('/campers/<int:id>', methods=['GET'])
def get_camper(id):
    camper = Camper.query.get(id)
    if camper:
        return jsonify(camper.to_dict(include_signups=True))
    return make_response(jsonify({'error': 'Camper not found'}), 404)

@app.route('/campers', methods=['POST'])
def create_camper():
    data = request.get_json()
    if not data:
        return make_response(jsonify({'errors': ['Invalid JSON payload']}), 400)
    try:
        name = data.get('name')
        age = data.get('age')
        if name is None or age is None:
            return make_response(jsonify({'errors': ['name and age are required']}), 400)
        camper = Camper(name=name, age=age)
        db.session.add(camper)
        db.session.commit()
        return make_response(jsonify(camper.to_dict()), 201)
    except ValueError as e:
        return make_response(jsonify({'errors': [str(e)]}), 400)

@app.route('/campers/<int:id>', methods=['PATCH'])
def update_camper(id):
    camper = Camper.query.get(id)
    if not camper:
        return make_response(jsonify({'error': 'Camper not found'}), 404)
    data = request.get_json()
    try:
        if 'name' in data:
            camper.name = data['name']
        if 'age' in data:
            camper.age = data['age']
        db.session.commit()
        return make_response(jsonify(camper.to_dict()), 202)
    except ValueError as e:
        return make_response(jsonify({'errors': [str(e)]}), 400)

@app.route('/activities', methods=['GET'])
def get_activities():
    activities = Activity.query.all()
    return jsonify([activity.to_dict() for activity in activities])

@app.route('/activities/<int:id>', methods=['DELETE'])
def delete_activity(id):
    activity = Activity.query.get(id)
    if activity:
        db.session.delete(activity)
        db.session.commit()
        return make_response('', 204)
    return make_response(jsonify({'error': 'Activity not found'}), 404)

@app.route('/signups', methods=['POST'])
def create_signup():
    data = request.get_json()
    if not data:
        return make_response(jsonify({'errors': ['Invalid JSON payload']}), 400)
    try:
        time = data.get('time')
        camper_id = data.get('camper_id')
        activity_id = data.get('activity_id')
        if time is None or camper_id is None or activity_id is None:
            return make_response(jsonify({'errors': ['time, camper_id, and activity_id are required']}), 400)
        # Check if camper and activity exist
        camper = Camper.query.get(camper_id)
        activity = Activity.query.get(activity_id)
        if not camper:
            return make_response(jsonify({'errors': ['Camper not found']}), 400)
        if not activity:
            return make_response(jsonify({'errors': ['Activity not found']}), 400)
        signup = Signup(time=time, camper_id=camper_id, activity_id=activity_id)
        db.session.add(signup)
        db.session.commit()
        return make_response(jsonify(signup.to_dict()), 201)
    except ValueError as e:
        return make_response(jsonify({'errors': [str(e)]}), 400)

if __name__ == '__main__':
    app.run(port=5555, debug=True)
