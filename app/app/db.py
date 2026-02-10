import os


BASE_DIR = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))

#Configuración para SQLite3
SQLITE = {
    "default": {
        "ENGINE": "django.db.backends.sqlite3",
        "NAME": os.path.join(BASE_DIR, "db-hades.sqlite3"),
    }
}

#Configuración para Postgresql
POSTGRESQL = {
    "default": {
        "ENGINE": "django.db.backends.postgresql",
        "NAME": "hades-database",
        "USER": "postgres",
        "PASSWORD": "1234",
        "HOST": "localhost",
        "PORT": 5432,
    }
}
