import os
import sys
from pathlib import Path

basedir = Path(__file__).parent

class Config:
    SECRET_KEY = os.environ.get('SECRET_KEY') or 'dev-secret-key-change-in-production'
    SQLALCHEMY_DATABASE_URI = os.environ.get('DATABASE_URL') or \
        f'sqlite:///{basedir}/instance/elearning.db'
    SQLALCHEMY_TRACK_MODIFICATIONS = False

    UPLOAD_FOLDER = basedir / 'app' / 'uploads'
    MAX_CONTENT_LENGTH = 5 * 1024 * 1024
    ALLOWED_EXTENSIONS = {'png', 'jpg', 'jpeg', 'gif', 'webp'}

    PASS_SALT = b'elearning-salt-change-in-production'

class DevelopmentConfig(Config):
    DEBUG = True

class ProductionConfig(Config):
    DEBUG = False

class RailwayConfig(Config):
    DEBUG = False
    SQLALCHEMY_DATABASE_URI = os.environ.get('DATABASE_URL') or \
        f'sqlite:///{basedir}/instance/elearning.db'
    UPLOAD_FOLDER = basedir / 'app' / 'uploads'

class PortableConfig(Config):
    DEBUG = False

config = {
    'development': DevelopmentConfig,
    'production': ProductionConfig,
    'railway': RailwayConfig,
    'portable': PortableConfig,
    'default': DevelopmentConfig
}

def get_db_uri():
    if getattr(sys, 'frozen', False):
        exe_dir = Path(sys.executable).parent
        return f'sqlite:///{exe_dir}/elearning.db'
    return config['default'].SQLALCHEMY_DATABASE_URI

def get_upload_folder():
    if getattr(sys, 'frozen', False):
        exe_dir = Path(sys.executable).parent
        return exe_dir / 'uploads'
    return basedir / 'app' / 'uploads'