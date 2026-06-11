from .views import *
from fastapi import FastAPI
from sqladmin import Admin
from meiman_copy_app.database.db import engine


def setup_admin(store_app: FastAPI):
    admin = Admin(store_app, engine)
    admin.add_view(UserProfileAdmin)
