from dataclasses import dataclass

from environs import Env


@dataclass
class Django:
    secret_key: str
    debug: bool


@dataclass
class DataBase:
    user: str
    password: str
    db_name: str
    host: str


@dataclass
class Config:
    django: Django
    db: DataBase


def load_config(path: str) -> Config:
    env = Env()
    env.read_env(path)

    return Config(
                  django=Django(
                      secret_key=env.str('SECRET_KEY', 'django-insecure-local-development-key'),
                      debug=env.bool('DEBUG', True)
                  ),
                  db=DataBase(
                      db_name=env.str('POSTGRES_DB', 'django_db'),
                      user=env.str('POSTGRES_USER', 'django'),
                      password=env.str('POSTGRES_PASSWORD', 'django'),
                      host=env.str('DB_HOST', '')
                  )
              )
