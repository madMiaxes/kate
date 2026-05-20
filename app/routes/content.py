from flask import Blueprint, render_template, request, redirect, url_for, flash
from flask_login import current_user
from app import db
from app.models import Section, Topic, Content, TopicProgress, Bookmark

bp = Blueprint('content', __name__)

@bp.route('/')
def index():
    sections = Section.query.order_by(Section.order_index).all()
    recent_topics = []
    if current_user.is_authenticated:
        recent_topics = Topic.query.join(Section).order_by(Topic.created_at.desc()).limit(5).all()
    return render_template('index.html', sections=sections, recent_topics=recent_topics)

@bp.route('/section/<int:section_id>')
def section(section_id):
    section = Section.query.get_or_404(section_id)
    topics = Topic.query.filter_by(section_id=section_id).order_by(Topic.order_index).all()
    return render_template('content/section.html', section=section, topics=topics)

@bp.route('/topic/<int:topic_id>')
def topic(topic_id):
    topic = Topic.query.get_or_404(topic_id)
    contents = Content.query.filter_by(topic_id=topic_id).order_by(Content.order_index).all()
    test = topic.tests.first()
    topic_progress = None
    is_bookmarked = False
    if current_user.is_authenticated:
        topic_progress = TopicProgress.query.filter_by(user_id=current_user.id, topic_id=topic_id).first()
        bookmark = Bookmark.query.filter_by(user_id=current_user.id, topic_id=topic_id).first()
        is_bookmarked = bookmark is not None
    all_topics = Topic.query.filter_by(section_id=topic.section_id).order_by(Topic.order_index).all()
    topic_index = all_topics.index(topic)
    prev_topic = all_topics[topic_index - 1] if topic_index > 0 else None
    next_topic = all_topics[topic_index + 1] if topic_index < len(all_topics) - 1 else None
    return render_template('content/topic.html',
                         topic=topic,
                         contents=contents,
                         test=test,
                         topic_progress=topic_progress,
                         is_bookmarked=is_bookmarked,
                         prev_topic=prev_topic,
                         next_topic=next_topic)

@bp.route('/search')
def search():
    query = request.args.get('q', '')
    results = []
    if query:
        topics = Topic.query.filter(Topic.title.ilike(f'%{query}%')).all()
        sections = Section.query.filter(Section.title.ilike(f'%{query}%')).all()
        results = {'topics': topics, 'sections': sections}
    return render_template('content/search.html', query=query, results=results)

@bp.route('/bookmark/<int:topic_id>', methods=['POST'])
def bookmark(topic_id):
    if not current_user.is_authenticated:
        flash('Please login to bookmark topics', 'warning')
        return redirect(url_for('auth.login'))
    existing = Bookmark.query.filter_by(user_id=current_user.id, topic_id=topic_id).first()
    if existing:
        db.session.delete(existing)
        db.session.commit()
        flash('Bookmark removed', 'info')
    else:
        bookmark = Bookmark(user_id=current_user.id, topic_id=topic_id)
        db.session.add(bookmark)
        db.session.commit()
        flash('Topic bookmarked', 'success')
    return redirect(url_for('content.topic', topic_id=topic_id))