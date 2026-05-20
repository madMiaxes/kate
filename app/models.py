from datetime import datetime
from app import db, login_manager
from flask_login import UserMixin
import bcrypt

class User(UserMixin, db.Model):
    __tablename__ = 'users'

    id = db.Column(db.Integer, primary_key=True)
    username = db.Column(db.String(80), unique=True, nullable=False)
    email = db.Column(db.String(120), unique=True, nullable=False)
    password_hash = db.Column(db.String(120), nullable=False)
    role = db.Column(db.String(20), default='student')
    created_at = db.Column(db.DateTime, default=datetime.utcnow)

    progress = db.relationship('TopicProgress', backref='user', lazy='dynamic')
    bookmarks = db.relationship('Bookmark', backref='user', lazy='dynamic')
    test_results = db.relationship('TestResult', backref='user', lazy='dynamic')

    def set_password(self, password):
        self.password_hash = bcrypt.hashpw(password.encode('utf-8'), bcrypt.gensalt()).decode('utf-8')

    def check_password(self, password):
        return bcrypt.checkpw(password.encode('utf-8'), self.password_hash.encode('utf-8'))

    def is_admin(self):
        return self.role == 'admin'

class Section(db.Model):
    __tablename__ = 'sections'

    id = db.Column(db.Integer, primary_key=True)
    title = db.Column(db.String(200), nullable=False)
    description = db.Column(db.Text)
    order_index = db.Column(db.Integer, default=0)
    created_at = db.Column(db.DateTime, default=datetime.utcnow)

    topics = db.relationship('Topic', backref='section', lazy='dynamic',
                             order_by='Topic.order_index', cascade='all, delete-orphan')

    def __repr__(self):
        return f'<Section {self.title}>'

class Topic(db.Model):
    __tablename__ = 'topics'

    id = db.Column(db.Integer, primary_key=True)
    section_id = db.Column(db.Integer, db.ForeignKey('sections.id'), nullable=False)
    title = db.Column(db.String(200), nullable=False)
    order_index = db.Column(db.Integer, default=0)
    created_at = db.Column(db.DateTime, default=datetime.utcnow)

    contents = db.relationship('Content', backref='topic', lazy='dynamic',
                              order_by='Content.order_index', cascade='all, delete-orphan')
    tests = db.relationship('Test', backref='topic', lazy='dynamic', cascade='all, delete-orphan')
    progress = db.relationship('TopicProgress', backref='topic', lazy='dynamic')
    bookmarks = db.relationship('Bookmark', backref='topic', lazy='dynamic', cascade='all, delete-orphan')

    def __repr__(self):
        return f'<Topic {self.title}>'

    def get_completion_for_user(self, user_id):
        progress = TopicProgress.query.filter_by(user_id=user_id, topic_id=self.id).first()
        return progress.completed if progress else False

class Content(db.Model):
    __tablename__ = 'contents'

    id = db.Column(db.Integer, primary_key=True)
    topic_id = db.Column(db.Integer, db.ForeignKey('topics.id'), nullable=False)
    content_type = db.Column(db.String(20), default='text')
    content_text = db.Column(db.Text)
    content_image = db.Column(db.String(300))
    order_index = db.Column(db.Integer, default=0)

    def __repr__(self):
        return f'<Content {self.id} for topic {self.topic_id}>'

class Test(db.Model):
    __tablename__ = 'tests'

    id = db.Column(db.Integer, primary_key=True)
    topic_id = db.Column(db.Integer, db.ForeignKey('topics.id'), nullable=False)
    title = db.Column(db.String(200), nullable=False)
    description = db.Column(db.Text)
    passing_score = db.Column(db.Integer, default=70)

    questions = db.relationship('Question', backref='test', lazy='dynamic',
                               order_by='Question.order_index', cascade='all, delete-orphan')
    results = db.relationship('TestResult', backref='test', lazy='dynamic')

    def __repr__(self):
        return f'<Test {self.title}>'

class Question(db.Model):
    __tablename__ = 'questions'

    id = db.Column(db.Integer, primary_key=True)
    test_id = db.Column(db.Integer, db.ForeignKey('tests.id'), nullable=False)
    question_type = db.Column(db.String(20), nullable=False)
    question_text = db.Column(db.Text, nullable=False)
    options = db.Column(db.Text)
    correct_answer = db.Column(db.Text, nullable=False)
    order_index = db.Column(db.Integer, default=0)

    def __repr__(self):
        return f'<Question {self.id}>'

    def get_options(self):
        if self.options:
            import json
            return json.loads(self.options)
        return []

    def set_options(self, options_list):
        import json
        self.options = json.dumps(options_list)

class TestResult(db.Model):
    __tablename__ = 'test_results'

    id = db.Column(db.Integer, primary_key=True)
    user_id = db.Column(db.Integer, db.ForeignKey('users.id'), nullable=False)
    test_id = db.Column(db.Integer, db.ForeignKey('tests.id'), nullable=False)
    score = db.Column(db.Float)
    answers = db.Column(db.Text)
    completed_at = db.Column(db.DateTime, default=datetime.utcnow)

    def __repr__(self):
        return f'<TestResult {self.id} user={self.user_id} test={self.test_id}>'

    def get_answers(self):
        if self.answers:
            import json
            return json.loads(self.answers)
        return []

    def set_answers(self, answers_dict):
        import json
        self.answers = json.dumps(answers_dict)

    def is_passed(self):
        return self.score >= self.test.passing_score

class TopicProgress(db.Model):
    __tablename__ = 'topic_progress'

    id = db.Column(db.Integer, primary_key=True)
    user_id = db.Column(db.Integer, db.ForeignKey('users.id'), nullable=False)
    topic_id = db.Column(db.Integer, db.ForeignKey('topics.id'), nullable=False)
    completed = db.Column(db.Boolean, default=False)
    progress_percent = db.Column(db.Integer, default=0)

    __table_args__ = (db.UniqueConstraint('user_id', 'topic_id', name='unique_user_topic_progress'),)

    def __repr__(self):
        return f'<TopicProgress user={self.user_id} topic={self.topic_id}>'

class Bookmark(db.Model):
    __tablename__ = 'bookmarks'

    id = db.Column(db.Integer, primary_key=True)
    user_id = db.Column(db.Integer, db.ForeignKey('users.id'), nullable=False)
    topic_id = db.Column(db.Integer, db.ForeignKey('topics.id'), nullable=False)
    created_at = db.Column(db.DateTime, default=datetime.utcnow)

    __table_args__ = (db.UniqueConstraint('user_id', 'topic_id', name='unique_user_topic_bookmark'),)

    def __repr__(self):
        return f'<Bookmark user={self.user_id} topic={self.topic_id}>'