import os

class Config:
    SECRET_KEY = 'domiciliation2026-secret-key'
    DEBUG = True
    BASE_DIR = os.path.abspath(os.path.dirname(__file__))
    INSTANCE_PATH = os.path.join(BASE_DIR, 'instance')
    DATABASE_PATH = os.path.join(INSTANCE_PATH, 'domiciliation.db')
    SQLALCHEMY_DATABASE_URI = f'sqlite:///{DATABASE_PATH}'
    ADMIN_USERNAME = 'admin'
    ADMIN_PASSWORD = 'admin123'  # in production change, here for demo