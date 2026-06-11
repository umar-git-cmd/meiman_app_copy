from meiman_copy_app.database.models import UserProfile
from sqladmin import ModelView



class UserProfileAdmin(ModelView, model=UserProfile):
    column_list = [UserProfile.first_name, UserProfile.last_name]



