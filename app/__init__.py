from flask import Flask
from flask_sqlalchemy import SQLAlchemy
import os
import secrets

db = SQLAlchemy()

def create_app():
    app = Flask(__name__, template_folder='templates', static_folder='static')

    # Database configuration
    app.config['SQLALCHEMY_DATABASE_URI'] = 'sqlite:///scheduler.db'
    app.config['SQLALCHEMY_TRACK_MODIFICATIONS'] = False
    app.config['SECRET_KEY'] = os.environ.get('SECRET_KEY') or secrets.token_hex(32)

    # Initialize database
    db.init_app(app)

    # Create tables
    with app.app_context():
        from app.models import Activity, Milestone, User, DailyCheck, DailyProgress
        db.create_all()

        # Create default admin user
        admin_user = User.query.filter_by(username='admin').first()
        if not admin_user:
            admin_user = User(username='admin')
            admin_user.set_password('admin123')
            db.session.add(admin_user)
            db.session.commit()

        # Initialize default data only if empty
        if Activity.query.first() is None:
            init_default_data()

    from app.routes import main_bp
    app.register_blueprint(main_bp)

    return app

def init_default_data():
    from app.models import Activity, Milestone

    # Default activities for each day
    default_activities = [
        # Monday
        Activity(name='뉴스레터', emoji='📰', day_of_week=0, category='daily', is_daily=True, color_class='newsletter'),
        Activity(name='매경 신문읽기', emoji='📄', day_of_week=0, category='daily', is_daily=True, color_class='news'),
        Activity(name='구직활동', emoji='💼', day_of_week=0, category='daily', is_daily=True, color_class='job'),
        Activity(name='알고리즘', emoji='🔢', day_of_week=0, category='algorithm', is_daily=False, color_class='algorithm'),

        # Tuesday
        Activity(name='뉴스레터', emoji='📰', day_of_week=1, category='daily', is_daily=True, color_class='newsletter'),
        Activity(name='매경 신문읽기', emoji='📄', day_of_week=1, category='daily', is_daily=True, color_class='news'),
        Activity(name='구직활동', emoji='💼', day_of_week=1, category='daily', is_daily=True, color_class='job'),
        Activity(name='AI', emoji='🤖', day_of_week=1, category='ai', is_daily=False, color_class='ai'),

        # Wednesday
        Activity(name='뉴스레터', emoji='📰', day_of_week=2, category='daily', is_daily=True, color_class='newsletter'),
        Activity(name='매경 신문읽기', emoji='📄', day_of_week=2, category='daily', is_daily=True, color_class='news'),
        Activity(name='구직활동', emoji='💼', day_of_week=2, category='daily', is_daily=True, color_class='job'),
        Activity(name='IT 자기개발 1', emoji='📖', day_of_week=2, category='book', is_daily=False, color_class='book'),

        # Thursday
        Activity(name='뉴스레터', emoji='📰', day_of_week=3, category='daily', is_daily=True, color_class='newsletter'),
        Activity(name='매경 신문읽기', emoji='📄', day_of_week=3, category='daily', is_daily=True, color_class='news'),
        Activity(name='구직활동', emoji='💼', day_of_week=3, category='daily', is_daily=True, color_class='job'),
        Activity(name='IT 자기개발 2', emoji='📑', day_of_week=3, category='reading', is_daily=False, color_class='reading'),

        # Friday
        Activity(name='뉴스레터', emoji='📰', day_of_week=4, category='daily', is_daily=True, color_class='newsletter'),
        Activity(name='매경 신문읽기', emoji='📄', day_of_week=4, category='daily', is_daily=True, color_class='news'),
        Activity(name='구직활동', emoji='💼', day_of_week=4, category='daily', is_daily=True, color_class='job'),
        Activity(name='IT 개발', emoji='💻', day_of_week=4, category='development', is_daily=False, color_class='development'),

        # Saturday
        Activity(name='뉴스레터', emoji='📰', day_of_week=5, category='daily', is_daily=True, color_class='newsletter'),
        Activity(name='매경 신문읽기', emoji='📄', day_of_week=5, category='daily', is_daily=True, color_class='news'),
        Activity(name='구직활동', emoji='💼', day_of_week=5, category='daily', is_daily=True, color_class='job'),
        Activity(name='멀티미디어학 학습', emoji='🎬', day_of_week=5, category='multimedia', is_daily=False, color_class='multimedia'),

        # Sunday
        Activity(name='뉴스레터', emoji='📰', day_of_week=6, category='daily', is_daily=True, color_class='newsletter'),
        Activity(name='매경 신문읽기', emoji='📄', day_of_week=6, category='daily', is_daily=True, color_class='news'),
        Activity(name='구직활동', emoji='💼', day_of_week=6, category='daily', is_daily=True, color_class='job'),
        Activity(name='자율학습', emoji='✨', day_of_week=6, category='autonomous', is_daily=False, color_class='autonomous'),
    ]

    for activity in default_activities:
        db.session.add(activity)

    # Default milestones
    default_milestones = [
        Milestone(title='알고리즘', description='Code Up / Baekjoon', category='algorithm', emoji='🔢', completed=False),
        Milestone(title='AI', description='Claude Code (기본기, 하네스, 루프엔지니어링)', category='ai', emoji='🤖', completed=False),
        Milestone(title='IT 자기개발 1', description='Yes24 책읽기', category='book', emoji='📖', completed=False),
        Milestone(title='IT 자기개발 2', description='뉴스레터 / 간행물 심층 리딩', category='reading', emoji='📑', completed=False),
        Milestone(title='IT 개발', description='Do it Flask (Claude Code 실습)', category='development', emoji='💻', completed=False),
        Milestone(title='멀티미디어학 학습', description='컴활 2급 준비', category='multimedia', emoji='🎬', completed=False),
    ]

    for milestone in default_milestones:
        db.session.add(milestone)

    db.session.commit()
