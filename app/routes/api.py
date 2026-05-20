from flask import Blueprint, jsonify, request
from flask_login import current_user
from app.models import Section, Topic, Content, User, TopicProgress, Bookmark
from app import db

bp = Blueprint('api', __name__, url_prefix='/api')

@bp.route('/sections')
def get_sections():
    sections = Section.query.order_by(Section.order_index).all()
    return jsonify([{
        'id': s.id,
        'title': s.title,
        'description': s.description,
        'topic_count': s.topics.count()
    } for s in sections])

@bp.route('/topics')
def get_topics():
    section_id = request.args.get('section_id')
    if section_id:
        topics = Topic.query.filter_by(section_id=section_id).order_by(Topic.order_index).all()
    else:
        topics = Topic.query.all()
    return jsonify([{
        'id': t.id,
        'section_id': t.section_id,
        'title': t.title
    } for t in topics])

@bp.route('/search')
def search():
    query = request.args.get('q', '')
    if not query:
        return jsonify([])
    topics = Topic.query.filter(Topic.title.ilike(f'%{query}%')).all()
    return jsonify([{
        'id': t.id,
        'title': t.title,
        'section': t.section.title
    } for t in topics])

@bp.route('/progress')
def get_progress():
    if not current_user.is_authenticated:
        return jsonify({'error': 'Unauthorized'}), 401
    progress = TopicProgress.query.filter_by(user_id=current_user.id).all()
    bookmarks = Bookmark.query.filter_by(user_id=current_user.id).all()
    return jsonify({
        'progress': {p.topic_id: {'completed': p.completed, 'percent': p.progress_percent}
                     for p in progress},
        'bookmarks': [b.topic_id for b in bookmarks]
    })