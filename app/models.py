from app import db
from datetime import datetime
from werkzeug.security import generate_password_hash, check_password_hash

class User(db.Model):
    __tablename__ = 'users'

    id = db.Column(db.Integer, primary_key=True)
    username = db.Column(db.String(80), unique=True, nullable=False)
    password_hash = db.Column(db.String(255), nullable=False)
    created_at = db.Column(db.DateTime, default=datetime.utcnow)

    def set_password(self, password):
        self.password_hash = generate_password_hash(password, method='pbkdf2:sha256')

    def check_password(self, password):
        return check_password_hash(self.password_hash, password)

    def to_dict(self):
        return {
            'id': self.id,
            'username': self.username
        }

class Activity(db.Model):
    __tablename__ = 'activities'

    id = db.Column(db.Integer, primary_key=True)
    name = db.Column(db.String(100), nullable=False)
    emoji = db.Column(db.String(10), default='✨')
    day_of_week = db.Column(db.Integer, nullable=False)  # 0=Monday, 1=Tuesday, ..., 6=Sunday
    category = db.Column(db.String(50), nullable=False)  # 'daily', 'algorithm', 'ai', 'book', 'reading', 'development', 'multimedia', 'autonomous'
    is_daily = db.Column(db.Boolean, default=False)  # 매일 반복되는지 여부
    color_class = db.Column(db.String(50), default='newsletter')
    completed = db.Column(db.Boolean, default=False)  # 완료 여부
    created_at = db.Column(db.DateTime, default=datetime.utcnow)
    checks = db.relationship('DailyCheck', backref='activity', cascade='all, delete-orphan')

    def to_dict(self):
        return {
            'id': self.id,
            'name': self.name,
            'emoji': self.emoji,
            'day_of_week': self.day_of_week,
            'category': self.category,
            'is_daily': self.is_daily,
            'color_class': self.color_class,
            'completed': self.completed
        }


class DailyCheck(db.Model):
    __tablename__ = 'daily_checks'
    __table_args__ = (db.UniqueConstraint('activity_id', 'date'),)

    id = db.Column(db.Integer, primary_key=True)
    activity_id = db.Column(db.Integer, db.ForeignKey('activities.id'), nullable=False)
    date = db.Column(db.Date, nullable=False)
    created_at = db.Column(db.DateTime, default=datetime.utcnow)


class DailyProgress(db.Model):
    __tablename__ = 'daily_progress'

    id = db.Column(db.Integer, primary_key=True)
    date = db.Column(db.Date, nullable=False, unique=True)
    total = db.Column(db.Integer, nullable=False, default=0)
    done = db.Column(db.Integer, nullable=False, default=0)
    completed = db.Column(db.Boolean, nullable=False, default=False)
    completed_at = db.Column(db.DateTime, nullable=True)

    def to_dict(self):
        return {
            'date': self.date.isoformat(),
            'total': self.total,
            'done': self.done,
            'completed': self.completed,
            'completed_at': self.completed_at.isoformat() if self.completed_at else None
        }


class Milestone(db.Model):
    __tablename__ = 'milestones'

    id = db.Column(db.Integer, primary_key=True)
    title = db.Column(db.String(100), nullable=False)
    description = db.Column(db.Text, nullable=True)
    category = db.Column(db.String(50), nullable=False, unique=True)
    emoji = db.Column(db.String(10), default='📌')
    completed = db.Column(db.Boolean, default=False)
    created_at = db.Column(db.DateTime, default=datetime.utcnow)

    def to_dict(self):
        return {
            'id': self.id,
            'title': self.title,
            'description': self.description,
            'category': self.category,
            'emoji': self.emoji,
            'completed': self.completed
        }
