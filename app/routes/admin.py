from flask import Blueprint, render_template, request, redirect, url_for, flash, jsonify, current_app
from flask_login import login_required, current_user
from werkzeug.utils import secure_filename
from app import db
from app.models import Section, Topic, Content, Test, Question, User, TopicProgress, TestResult
import os
import json

bp = Blueprint('admin', __name__, url_prefix='/admin')

def admin_required(f):
    from functools import wraps
    @wraps(f)
    def decorated_function(*args, **kwargs):
        if not current_user.is_authenticated or not current_user.is_admin():
            flash('Admin access required', 'danger')
            return redirect(url_for('content.index'))
        return f(*args, **kwargs)
    return decorated_function

@bp.route('/')
@login_required
@admin_required
def index():
    sections = Section.query.order_by(Section.order_index).all()
    stats = {
        'users': User.query.count(),
        'sections': Section.query.count(),
        'topics': Topic.query.count(),
        'tests': Test.query.count()
    }
    return render_template('admin/index.html', sections=sections, stats=stats)

@bp.route('/users')
@login_required
@admin_required
def users():
    users = User.query.all()
    return render_template('admin/users.html', users=users)

@bp.route('/stats')
@login_required
@admin_required
def stats():
    total_progress = TopicProgress.query.count()
    total_tests_taken = TestResult.query.count()
    avg_score = db.session.query(db.func.avg(TestResult.score)).scalar() or 0
    passed_tests = TestResult.query.filter(TestResult.score >= 70).count()
    recent_results = TestResult.query.order_by(TestResult.completed_at.desc()).limit(20).all()
    return render_template('admin/stats.html',
                         total_progress=total_progress,
                         total_tests_taken=total_tests_taken,
                         avg_score=avg_score,
                         passed_tests=passed_tests,
                         recent_results=recent_results)

@bp.route('/section/create', methods=['POST'])
@login_required
@admin_required
def create_section():
    title = request.form.get('title')
    description = request.form.get('description', '')
    order_index = request.form.get('order_index', 0)
    section = Section(title=title, description=description, order_index=order_index)
    db.session.add(section)
    db.session.commit()
    flash('Раздел создан', 'success')
    return redirect(url_for('admin.index'))

@bp.route('/section/<int:section_id>/edit', methods=['GET', 'POST'])
@login_required
@admin_required
def edit_section(section_id):
    section = Section.query.get_or_404(section_id)
    if request.method == 'POST':
        section.title = request.form.get('title', section.title)
        section.description = request.form.get('description', section.description)
        section.order_index = request.form.get('order_index', section.order_index)
        db.session.commit()
        flash('Раздел обновлён', 'success')
        return redirect(url_for('admin.edit_section', section_id=section_id))
    return render_template('admin/section_edit.html', section=section)

@bp.route('/section/<int:section_id>/delete', methods=['POST'])
@login_required
@admin_required
def delete_section(section_id):
    section = Section.query.get_or_404(section_id)
    db.session.delete(section)
    db.session.commit()
    flash('Раздел удалён', 'info')
    return redirect(url_for('admin.index'))

@bp.route('/topic/create', methods=['POST'])
@login_required
@admin_required
def create_topic():
    section_id = request.form.get('section_id')
    title = request.form.get('title')
    order_index = request.form.get('order_index', 0)
    topic = Topic(section_id=section_id, title=title, order_index=order_index)
    db.session.add(topic)
    db.session.commit()
    flash('Тема создана', 'success')
    return redirect(url_for('admin.topic_edit', topic_id=topic.id))

@bp.route('/topic/<int:topic_id>/edit', methods=['GET', 'POST'])
@login_required
@admin_required
def edit_topic(topic_id):
    topic = Topic.query.get_or_404(topic_id)
    if request.method == 'POST':
        topic.title = request.form.get('title', topic.title)
        topic.order_index = request.form.get('order_index', topic.order_index)
        db.session.commit()
        flash('Тема обновлена', 'success')
        return redirect(url_for('admin.section_view', section_id=topic.section_id))
    contents = Content.query.filter_by(topic_id=topic_id).order_by(Content.order_index).all()
    test = topic.tests.first()
    questions = []
    if test:
        questions = Question.query.filter_by(test_id=test.id).order_by(Question.order_index).all()
    return render_template('admin/topic_edit.html',
                         topic=topic,
                         contents=contents,
                         test=test,
                         questions=questions)

@bp.route('/topic/<int:topic_id>/delete', methods=['POST'])
@login_required
@admin_required
def delete_topic(topic_id):
    topic = Topic.query.get_or_404(topic_id)
    section_id = topic.section_id
    db.session.delete(topic)
    db.session.commit()
    flash('Тема удалена', 'info')
    return redirect(url_for('admin.section_view', section_id=section_id))

@bp.route('/section/<int:section_id>')
@login_required
@admin_required
def section_view(section_id):
    section = Section.query.get_or_404(section_id)
    topics = Topic.query.filter_by(section_id=section_id).order_by(Topic.order_index).all()
    return render_template('admin/section_view.html', section=section, topics=topics)

@bp.route('/topic/<int:topic_id>')
@login_required
@admin_required
def topic_edit(topic_id):
    topic = Topic.query.get_or_404(topic_id)
    contents = Content.query.filter_by(topic_id=topic_id).order_by(Content.order_index).all()
    test = topic.tests.first()
    questions = []
    if test:
        questions = Question.query.filter_by(test_id=test.id).order_by(Question.order_index).all()
    return render_template('admin/topic_edit.html',
                         topic=topic,
                         contents=contents,
                         test=test,
                         questions=questions)

@bp.route('/topic/<int:topic_id>/content', methods=['POST'])
@login_required
@admin_required
def add_content(topic_id):
    topic = Topic.query.get_or_404(topic_id)
    content_type = request.form.get('content_type', 'text')
    content_text = request.form.get('content_text', '')
    content_image = request.form.get('content_image', '')
    order_index = request.form.get('order_index', 0)

    content = Content(
        topic_id=topic_id,
        content_type=content_type,
        content_text=content_text,
        content_image=content_image if content_image else None,
        order_index=order_index
    )
    db.session.add(content)
    db.session.commit()
    flash('Контент добавлен', 'success')
    return redirect(url_for('admin.topic_edit', topic_id=topic_id))

@bp.route('/content/<int:content_id>/edit', methods=['GET', 'POST'])
@login_required
@admin_required
def edit_content(content_id):
    content = Content.query.get_or_404(content_id)
    if request.method == 'POST':
        content.content_type = request.form.get('content_type', content.content_type)
        content.content_text = request.form.get('content_text', content.content_text)
        content.content_image = request.form.get('content_image', '') or None
        content.order_index = request.form.get('order_index', content.order_index)
        db.session.commit()
        flash('Контент обновлён', 'success')
        return redirect(url_for('admin.topic_edit', topic_id=content.topic_id))
    return render_template('admin/content_edit.html', content=content)

@bp.route('/content/<int:content_id>/delete', methods=['POST'])
@login_required
@admin_required
def delete_content(content_id):
    content = Content.query.get_or_404(content_id)
    topic_id = content.topic_id
    db.session.delete(content)
    db.session.commit()
    flash('Контент удалён', 'info')
    return redirect(url_for('admin.topic_edit', topic_id=topic_id))

@bp.route('/upload-image', methods=['POST'])
@login_required
@admin_required
def upload_image():
    if 'image' not in request.files:
        return jsonify({'error': 'No file provided'}), 400
    file = request.files['image']
    if file.filename == '':
        return jsonify({'error': 'No file selected'}), 400
    if file:
        filename = secure_filename(file.filename)
        upload_folder = current_app.config.get('UPLOAD_FOLDER', 'app/uploads')
        os.makedirs(upload_folder, exist_ok=True)
        file.save(os.path.join(upload_folder, filename))
        return jsonify({'url': f'/uploads/{filename}'})
    return jsonify({'error': 'Upload failed'}), 500

@bp.route('/test/create', methods=['POST'])
@login_required
@admin_required
def create_test():
    topic_id = request.form.get('topic_id')
    title = request.form.get('title')
    description = request.form.get('description', '')
    passing_score = request.form.get('passing_score', 70)

    existing_test = Test.query.filter_by(topic_id=topic_id).first()
    if existing_test:
        flash('Тест для этой темы уже существует', 'warning')
        return redirect(url_for('admin.topic_edit', topic_id=topic_id))

    test = Test(topic_id=topic_id, title=title, description=description, passing_score=passing_score)
    db.session.add(test)
    db.session.commit()
    flash('Тест создан', 'success')
    return redirect(url_for('admin.topic_edit', topic_id=topic_id))

@bp.route('/test/<int:test_id>/edit', methods=['GET', 'POST'])
@login_required
@admin_required
def edit_test(test_id):
    test = Test.query.get_or_404(test_id)
    if request.method == 'POST':
        test.title = request.form.get('title', test.title)
        test.description = request.form.get('description', test.description)
        test.passing_score = request.form.get('passing_score', test.passing_score)
        db.session.commit()
        flash('Тест обновлён', 'success')
        return redirect(url_for('admin.topic_edit', topic_id=test.topic_id))
    return render_template('admin/test_edit.html', test=test)

@bp.route('/test/<int:test_id>/delete', methods=['POST'])
@login_required
@admin_required
def delete_test(test_id):
    test = Test.query.get_or_404(test_id)
    topic_id = test.topic_id
    db.session.delete(test)
    db.session.commit()
    flash('Тест удалён', 'info')
    return redirect(url_for('admin.topic_edit', topic_id=topic_id))

@bp.route('/question/create', methods=['POST'])
@login_required
@admin_required
def add_question():
    test_id = request.form.get('test_id')
    question_type = request.form.get('question_type')
    question_text = request.form.get('question_text')
    options = request.form.get('options', '')
    correct_answer = request.form.get('correct_answer')
    order_index = request.form.get('order_index', 0)

    question = Question(
        test_id=test_id,
        question_type=question_type,
        question_text=question_text,
        order_index=order_index
    )

    if question_type in ['single', 'multiple']:
        options_list = [opt.strip() for opt in options.split('\n') if opt.strip()]
        question.set_options(options_list)
        correct_list = [opt.strip() for opt in correct_answer.split('\n') if opt.strip()]
        question.correct_answer = json.dumps(correct_list if question_type == 'multiple' else [correct_list[0]] if correct_list else [])
    else:
        question.correct_answer = json.dumps(correct_answer)

    db.session.add(question)
    db.session.commit()
    flash('Вопрос добавлен', 'success')
    test = Test.query.get(test_id)
    return redirect(url_for('admin.topic_edit', topic_id=test.topic_id))

@bp.route('/question/<int:question_id>/edit', methods=['GET', 'POST'])
@login_required
@admin_required
def edit_question(question_id):
    question = Question.query.get_or_404(question_id)
    if request.method == 'POST':
        question.question_type = request.form.get('question_type', question.question_type)
        question.question_text = request.form.get('question_text', question.question_text)
        question.order_index = request.form.get('order_index', question.order_index)

        options = request.form.get('options', '')
        correct_answer = request.form.get('correct_answer', '')

        if question.question_type in ['single', 'multiple']:
            options_list = [opt.strip() for opt in options.split('\n') if opt.strip()]
            question.set_options(options_list)
            correct_list = [opt.strip() for opt in correct_answer.split('\n') if opt.strip()]
            question.correct_answer = json.dumps(correct_list if question.question_type == 'multiple' else [correct_list[0]] if correct_list else [])
        else:
            question.correct_answer = json.dumps(correct_answer)

        db.session.commit()
        flash('Вопрос обновлён', 'success')
        return redirect(url_for('admin.topic_edit', topic_id=question.test.topic_id))
    return render_template('admin/question_edit.html', question=question)

@bp.route('/question/<int:question_id>/delete', methods=['POST'])
@login_required
@admin_required
def delete_question(question_id):
    question = Question.query.get_or_404(question_id)
    topic_id = question.test.topic_id
    db.session.delete(question)
    db.session.commit()
    flash('Вопрос удалён', 'info')
    return redirect(url_for('admin.topic_edit', topic_id=topic_id))