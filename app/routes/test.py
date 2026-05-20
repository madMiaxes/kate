from flask import Blueprint, render_template, request, redirect, url_for, flash, jsonify
from flask_login import login_required, current_user
from app import db
from app.models import Test, Question, TestResult, TopicProgress
import json

bp = Blueprint('test', __name__, url_prefix='/test')

@bp.route('/<int:test_id>')
@login_required
def take_test(test_id):
    test = Test.query.get_or_404(test_id)
    questions = Question.query.filter_by(test_id=test_id).order_by(Question.order_index).all()
    return render_template('content/test.html', test=test, questions=questions)

@bp.route('/<int:test_id>/submit', methods=['POST'])
@login_required
def submit_test(test_id):
    test = Test.query.get_or_404(test_id)
    questions = Question.query.filter_by(test_id=test_id).all()

    total_score = 0
    answers_data = {}

    for question in questions:
        question_key = f'question_{question.id}'
        user_answer = request.form.get(question_key)

        if question.question_type == 'single':
            correct = json.loads(question.correct_answer)
            is_correct = user_answer == correct
            if is_correct:
                total_score += 1
            answers_data[str(question.id)] = {'user': user_answer, 'correct': correct, 'is_correct': is_correct}

        elif question.question_type == 'multiple':
            correct_answers = set(json.loads(question.correct_answer))
            user_answers = set(request.form.getlist(question_key)) if user_answer else set()
            is_correct = user_answers == correct_answers
            if is_correct:
                total_score += 1
            answers_data[str(question.id)] = {
                'user': list(user_answers),
                'correct': list(correct_answers),
                'is_correct': is_correct
            }

        elif question.question_type == 'text':
            correct = json.loads(question.correct_answer).lower().strip()
            user_text = user_answer.lower().strip() if user_answer else ''
            is_correct = user_text == correct
            if is_correct:
                total_score += 1
            answers_data[str(question.id)] = {'user': user_answer, 'correct': correct, 'is_correct': is_correct}

    score_percent = (total_score / len(questions)) * 100 if questions else 0
    result = TestResult(
        user_id=current_user.id,
        test_id=test_id,
        score=score_percent
    )
    result.set_answers(answers_data)
    db.session.add(result)

    topic = test.topic
    progress = TopicProgress.query.filter_by(user_id=current_user.id, topic_id=topic.id).first()
    if not progress:
        progress = TopicProgress(user_id=current_user.id, topic_id=topic.id)
        db.session.add(progress)
    current_progress = progress.progress_percent or 0
    progress.progress_percent = max(current_progress, int(score_percent))
    if score_percent >= test.passing_score:
        progress.completed = True

    db.session.commit()
    return redirect(url_for('test.results', test_id=test_id, result_id=result.id))

@bp.route('/<int:test_id>/results/<int:result_id>')
@login_required
def results(test_id, result_id):
    test = Test.query.get_or_404(test_id)
    result = TestResult.query.get_or_404(result_id)
    if result.user_id != current_user.id:
        flash('You do not have access to this result', 'danger')
        return redirect(url_for('content.index'))
    answers = result.get_answers()
    questions = Question.query.filter_by(test_id=test_id).all()
    correct_count = sum(1 for a in answers.values() if a.get('is_correct'))
    total_count = len(questions)
    return render_template('content/results.html',
                         test=test,
                         result=result,
                         answers=answers,
                         questions=questions,
                         correct_count=correct_count,
                         total_count=total_count)