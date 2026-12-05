# what_to_watch/opinions_app/__init__.py

from pathlib import Path

from flask import Flask
from flask_migrate import Migrate
from flask_sqlalchemy import SQLAlchemy

from settings import Config

# Корневая директория проекта, в которой лежит каталог instance.
BASE_DIR = Path(__file__).resolve().parent.parent

app = Flask(__name__, instance_path=str(BASE_DIR / 'instance'))

app.config.from_object(Config)

db = SQLAlchemy(app)

migrate = Migrate(app, db)

# Модули импортируются в конце, чтобы избежать циклических импортов:
# они используют объекты app и db, созданные выше.
from . import models, forms, views, error_handlers, cli_commands  # noqa: E402,F401
