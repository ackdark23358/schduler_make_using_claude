from flask import Blueprint, render_template, request, jsonify, session, redirect, url_for
from app import db
from app.models import Activity, Milestone, User, DailyCheck, DailyProgress
from functools import wraps
from datetime import date, datetime

main_bp = Blueprint('main', __name__)

def login_required(f):
    @wraps(f)
    def decorated_function(*args, **kwargs):
        if 'user_id' not in session:
            return redirect(url_for('main.login'))
        return f(*args, **kwargs)
    return decorated_function

@main_bp.route('/')
def index():
    return render_template('index.html')

@main_bp.route('/schedule')
def schedule():
    return render_template('schedule.html')

@main_bp.route('/todo')
def todo():
    return render_template('todo.html')

@main_bp.route('/login', methods=['GET', 'POST'])
def login():
    if request.method == 'POST':
        data = request.get_json()
        username = data.get('username')
        password = data.get('password')

        user = User.query.filter_by(username=username).first()

        if user and user.check_password(password):
            session['user_id'] = user.id
            session['username'] = user.username
            return jsonify({'success': True})
        else:
            return jsonify({'success': False, 'message': '사용자명 또는 비밀번호가 잘못되었습니다.'}), 401

    return render_template('login.html')

@main_bp.route('/logout')
def logout():
    session.clear()
    return redirect(url_for('main.login'))

@main_bp.route('/admin')
@login_required
def admin():
    return render_template('admin.html')

@main_bp.route('/change-password', methods=['GET', 'POST'])
@login_required
def change_password():
    if request.method == 'POST':
        data = request.get_json()
        current_password = data.get('current_password')
        new_password = data.get('new_password')
        confirm_password = data.get('confirm_password')

        user = User.query.get(session.get('user_id'))

        # 현재 비밀번호 확인
        if not user or not user.check_password(current_password):
            return jsonify({'success': False, 'message': '현재 비밀번호가 잘못되었습니다.'}), 401

        # 새 비밀번호 확인
        if new_password != confirm_password:
            return jsonify({'success': False, 'message': '새 비밀번호가 일치하지 않습니다.'}), 400

        # 비밀번호 길이 체크
        if len(new_password) < 6:
            return jsonify({'success': False, 'message': '비밀번호는 최소 6자 이상이어야 합니다.'}), 400

        # 비밀번호 변경
        user.set_password(new_password)
        db.session.commit()

        return jsonify({'success': True, 'message': '비밀번호가 변경되었습니다.'})

    return render_template('change-password.html')

# API endpoints
@main_bp.route('/api/activities')
def get_activities():
    activities = Activity.query.all()
    return jsonify([activity.to_dict() for activity in activities])

@main_bp.route('/api/activities/<int:activity_id>', methods=['GET', 'DELETE'])
def activity_detail(activity_id):
    activity = Activity.query.get_or_404(activity_id)

    if request.method == 'DELETE':
        db.session.delete(activity)
        db.session.commit()
        return jsonify({'success': True, 'message': 'Activity deleted'})

    return jsonify(activity.to_dict())

@main_bp.route('/api/activities', methods=['POST'])
def create_activity():
    data = request.get_json()

    activity = Activity(
        name=data.get('name'),
        emoji=data.get('emoji', '✨'),
        day_of_week=data.get('day_of_week'),
        category=data.get('category', 'autonomous'),
        is_daily=data.get('is_daily', False),
        color_class=data.get('color_class', 'autonomous')
    )

    db.session.add(activity)
    db.session.commit()

    return jsonify(activity.to_dict()), 201

@main_bp.route('/api/activities/<int:activity_id>', methods=['PUT'])
def update_activity(activity_id):
    activity = Activity.query.get_or_404(activity_id)
    data = request.get_json()

    activity.name = data.get('name', activity.name)
    activity.emoji = data.get('emoji', activity.emoji)
    activity.day_of_week = data.get('day_of_week', activity.day_of_week)
    activity.category = data.get('category', activity.category)
    activity.is_daily = data.get('is_daily', activity.is_daily)
    activity.color_class = data.get('color_class', activity.color_class)
    activity.completed = data.get('completed', activity.completed)

    db.session.commit()
    return jsonify(activity.to_dict())

def parse_date_arg(value):
    try:
        return date.fromisoformat(value) if value else date.today()
    except ValueError:
        return None

def todo_activities(target):
    weekday = target.weekday()
    todays = Activity.query.filter_by(day_of_week=weekday).order_by(Activity.id).all()
    names = {a.name for a in todays}
    for a in Activity.query.filter_by(is_daily=True).order_by(Activity.id).all():
        if a.name not in names:
            todays.append(a)
            names.add(a.name)
    return todays

def checked_activity_ids(target, activities):
    return {
        c.activity_id for c in DailyCheck.query.filter(
            DailyCheck.date == target,
            DailyCheck.activity_id.in_([a.id for a in activities])
        ).all()
    }

def sync_daily_progress(target, total, done):
    progress = DailyProgress.query.filter_by(date=target).first()
    if not progress:
        progress = DailyProgress(date=target)
        db.session.add(progress)
    completed = total > 0 and done == total
    if completed and not progress.completed:
        progress.completed_at = datetime.now()
    elif not completed:
        progress.completed_at = None
    progress.total = total
    progress.done = done
    progress.completed = completed
    return progress

@main_bp.route('/api/todo')
def get_todo():
    target = parse_date_arg(request.args.get('date'))
    if target is None:
        return jsonify({'success': False, 'message': '잘못된 날짜 형식입니다.'}), 400

    todays = todo_activities(target)
    checked_ids = checked_activity_ids(target, todays)
    milestones = {m.category: m for m in Milestone.query.all()}

    items = []
    for a in todays:
        m = milestones.get(a.category)
        items.append({
            'activity_id': a.id,
            'name': a.name,
            'emoji': a.emoji,
            'category': a.category,
            'is_daily': a.is_daily,
            'milestone': m.to_dict() if m else None,
            'checked': a.id in checked_ids,
        })
    items.sort(key=lambda i: (not i['is_daily'], i['activity_id']))

    progress = sync_daily_progress(target, len(todays), len(checked_ids))
    db.session.commit()

    return jsonify({'date': target.isoformat(), 'items': items, 'progress': progress.to_dict()})

@main_bp.route('/api/todo/<int:activity_id>', methods=['PUT'])
def set_todo_check(activity_id):
    Activity.query.get_or_404(activity_id)
    data = request.get_json() or {}
    target = parse_date_arg(data.get('date'))
    if target is None:
        return jsonify({'success': False, 'message': '잘못된 날짜 형식입니다.'}), 400

    check = DailyCheck.query.filter_by(activity_id=activity_id, date=target).first()
    if data.get('checked'):
        if not check:
            db.session.add(DailyCheck(activity_id=activity_id, date=target))
    elif check:
        db.session.delete(check)
    db.session.flush()

    todays = todo_activities(target)
    progress = sync_daily_progress(target, len(todays), len(checked_activity_ids(target, todays)))
    db.session.commit()

    return jsonify({
        'success': True,
        'activity_id': activity_id,
        'checked': bool(data.get('checked')),
        'progress': progress.to_dict()
    })

@main_bp.route('/api/progress')
def get_progress_history():
    query = DailyProgress.query
    month = request.args.get('month')
    if month:
        try:
            first = datetime.strptime(month, '%Y-%m').date()
        except ValueError:
            return jsonify({'success': False, 'message': '잘못된 월 형식입니다.'}), 400
        next_first = date(first.year + first.month // 12, first.month % 12 + 1, 1)
        query = query.filter(DailyProgress.date >= first, DailyProgress.date < next_first)
    records = query.order_by(DailyProgress.date.desc()).all()
    return jsonify([r.to_dict() for r in records])

@main_bp.route('/api/milestones')
def get_milestones():
    milestones = Milestone.query.all()
    return jsonify([milestone.to_dict() for milestone in milestones])

@main_bp.route('/api/milestones/<int:milestone_id>', methods=['GET', 'DELETE'])
def milestone_detail(milestone_id):
    milestone = Milestone.query.get_or_404(milestone_id)

    if request.method == 'DELETE':
        db.session.delete(milestone)
        db.session.commit()
        return jsonify({'success': True, 'message': 'Milestone deleted'})

    return jsonify(milestone.to_dict())

@main_bp.route('/api/milestones', methods=['POST'])
def create_milestone():
    data = request.get_json()

    milestone = Milestone(
        title=data.get('title'),
        description=data.get('description', ''),
        category=data.get('category'),
        emoji=data.get('emoji', '📌'),
        completed=data.get('completed', False)
    )

    db.session.add(milestone)
    db.session.commit()

    return jsonify(milestone.to_dict()), 201

@main_bp.route('/api/milestones/<int:milestone_id>', methods=['PUT'])
def update_milestone(milestone_id):
    milestone = Milestone.query.get_or_404(milestone_id)
    data = request.get_json()

    milestone.title = data.get('title', milestone.title)
    milestone.description = data.get('description', milestone.description)
    milestone.category = data.get('category', milestone.category)
    milestone.emoji = data.get('emoji', milestone.emoji)
    milestone.completed = data.get('completed', milestone.completed)

    db.session.commit()
    return jsonify(milestone.to_dict())
