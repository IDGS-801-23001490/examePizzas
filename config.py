import os

class Config(object):
    SECRET_KEY = "ClaveSecretaPizzeria2024"
    SESSION_COOKIE_SECURE = False

class DevelopmentConfig(Config):
    DEBUG = True
    SQLALCHEMY_DATABASE_URI = 'mysql+pymysql://root:richigod2109@127.0.0.1/examePizzas'
    SQLALCHEMY_TRACK_MODIFICATIONS = False