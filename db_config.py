import os

from dotenv import load_dotenv
import pymysql
from pymysql.cursors import DictCursor

load_dotenv()


def get_required_env(name):
    value = os.environ.get(name)
    if not value:
        raise RuntimeError(f"Missing required setting {name}; add it to your .env file.")
    return value


db = {
    'host': os.environ.get('DB_HOST', 'localhost'),
    'user': os.environ.get('DB_USER', 'root'),
    'password': get_required_env('DB_PASSWORD'),
    'database': os.environ.get('DB_NAME', 'contacts'),
    'charset': 'utf8mb4',
    'cursorclass': DictCursor
}


def get_connection():
    return pymysql.connect(**db)