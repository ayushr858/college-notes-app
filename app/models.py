from datetime import datetime
from werkzeug.security import generate_password_hash, check_password_hash
from flask_login import UserMixin
from app import db, login
from sqlalchemy.dialects.postgresql import TSVECTOR
from sqlalchemy import Index, text

class User(UserMixin, db.Model):
    id = db.Column(db.Integer, primary_key=True)
    username = db.Column(db.String(64), index=True, unique=True)
    email = db.Column(db.String(120), index=True, unique=True)
    password_hash = db.Column(db.String(256))
    is_admin = db.Column(db.Boolean, default=False)
    documents = db.relationship('Document', backref='uploader', lazy='dynamic')
    ratings = db.relationship('Rating', backref='user', lazy='dynamic')

    def set_password(self, password):
        self.password_hash = generate_password_hash(password)

    def check_password(self, password):
        return check_password_hash(self.password_hash, password)

    def __repr__(self):
        return f'<User {self.username}>'

@login.user_loader
def load_user(id):
    return User.query.get(int(id))

class Document(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    title = db.Column(db.String(140))
    subject = db.Column(db.String(100), index=True)
    semester = db.Column(db.String(20))
    branch = db.Column(db.String(50))
    unit_chapter = db.Column(db.String(100))
    professor = db.Column(db.String(100))
    resource_type = db.Column(db.String(50))  # Notes, PYQ, Assignment, etc.
    file_path = db.Column(db.String(200))
    file_type = db.Column(db.String(10))
    extracted_text = db.Column(db.Text)  # For full-text search
    tags = db.Column(db.String(200))
    timestamp = db.Column(db.DateTime, index=True, default=datetime.utcnow)
    user_id = db.Column(db.Integer, db.ForeignKey('user.id'))
    is_approved = db.Column(db.Boolean, default=False)
    download_count = db.Column(db.Integer, default=0)
    
    # Relationship for ratings
    ratings = db.relationship('Rating', backref='document', lazy='dynamic')

    # Full text search vector (PostgreSQL specific, but we can define it here)
    # Note: For SQLite dev, this won't be used directly, but good for production
    # __ts_vector__ = db.Column(TSVECTOR)

    def __repr__(self):
        return f'<Document {self.title}>'
    
    def average_rating(self):
        ratings = [r.score for r in self.ratings]
        if not ratings:
            return 0
        return sum(ratings) / len(ratings)

class Rating(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    score = db.Column(db.Integer) # 1-5
    user_id = db.Column(db.Integer, db.ForeignKey('user.id'))
    document_id = db.Column(db.Integer, db.ForeignKey('document.id'))
    timestamp = db.Column(db.DateTime, default=datetime.utcnow)

class Report(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    reason = db.Column(db.String(200))
    document_id = db.Column(db.Integer, db.ForeignKey('document.id'))
    timestamp = db.Column(db.DateTime, default=datetime.utcnow)
    resolved = db.Column(db.Boolean, default=False)
