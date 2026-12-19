
from django.urls import path

from .views import (
    register_user,
    login_user,
    user_profile,
    logout_user,
    job_seeker_profile
)

urlpatterns = [
    path('register/', register_user, name='register'),

    path('login/', login_user, name='login'),

    path('profile/', user_profile, name='profile'),

    path('logout/', logout_user, name='logout'),

    path(
        'job-seeker/profile/',
        job_seeker_profile,
        name='job-seeker-profile'
    ),
]
