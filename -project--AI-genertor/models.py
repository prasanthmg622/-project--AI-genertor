from flask_sqlalchemy import SQLAlchemy
from datetime import datetime
import json
from flask_login import UserMixin
from werkzeug.security import generate_password_hash, check_password_hash

db = SQLAlchemy()

class User(UserMixin, db.Model):
    id = db.Column(db.Integer, primary_key=True)
    username = db.Column(db.String(80), unique=True, nullable=False)
    password_hash = db.Column(db.String(120), nullable=False)
    is_admin = db.Column(db.Boolean, default=False)

    def set_password(self, password):
        self.password_hash = generate_password_hash(password)

    def check_password(self, password):
        return check_password_hash(self.password_hash, password)

class Project(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    name = db.Column(db.String(100), nullable=False)
    description = db.Column(db.Text, nullable=False)
    domain = db.Column(db.String(50))
    budget = db.Column(db.Integer)
    skill_level = db.Column(db.String(50))
    college = db.Column(db.String(100))
    sensors_used = db.Column(db.Text) # Store as comma-separated or JSON
    # Store files as JSON: { "filename": "content", ... }
    files_json = db.Column(db.Text, nullable=False)
    created_at = db.Column(db.DateTime, default=datetime.utcnow)

    def to_dict(self):
        return {
            'id': self.id,
            'name': self.name,
            'description': self.description,
            'domain': self.domain,
            'budget': self.budget,
            'skill_level': self.skill_level,
            'college': self.college,
            'sensors_used': self.sensors_used,
            'files': json.loads(self.files_json),
            'created_at': self.created_at.strftime('%Y-%m-%d %H:%M:%S')
        }

class Sensor(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    name = db.Column(db.String(100), nullable=False)
    model = db.Column(db.String(100))
    category = db.Column(db.String(100))
    price_inr = db.Column(db.Integer)
    voltage = db.Column(db.String(50))
    interface = db.Column(db.String(50))
    datasheet_url = db.Column(db.String(255))
    image_url = db.Column(db.String(255))

class Template(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    name = db.Column(db.String(100), nullable=False)
    prompt_suffix = db.Column(db.Text, nullable=False)
    category = db.Column(db.String(50), nullable=False)
