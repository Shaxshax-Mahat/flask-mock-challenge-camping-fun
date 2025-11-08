import sys
import os
sys.path.append(os.path.join(os.path.dirname(__file__), 'server'))

from app import app, db
from models import Camper, Activity, Signup

with app.app_context():
    # Clear existing data
    db.session.query(Signup).delete()
    db.session.query(Camper).delete()
    db.session.query(Activity).delete()
    db.session.commit()

    # Create campers
    campers = [
        Camper(name="Caitlin", age=8),
        Camper(name="Lizzie", age=9),
        Camper(name="Nicholas Martinez", age=12),
        Camper(name="Ashley Delgado", age=11)
    ]
    db.session.add_all(campers)
    db.session.commit()

    # Create activities
    activities = [
        Activity(name="Archery", difficulty=2),
        Activity(name="Swimming", difficulty=3),
        Activity(name="Swim in the lake.", difficulty=3),
        Activity(name="Hiking by the stream.", difficulty=2),
        Activity(name="Listening to the birds chirp.", difficulty=1)
    ]
    db.session.add_all(activities)
    db.session.commit()

    # Create signups
    signups = [
        Signup(time=8, camper_id=3, activity_id=4),
        Signup(time=1, camper_id=3, activity_id=5),
        Signup(time=9, camper_id=4, activity_id=3)
    ]
    db.session.add_all(signups)
    db.session.commit()

    print("Database seeded successfully!")
