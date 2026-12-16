
from django.urls import path

from .views import job_list_create


urlpatterns = [
    path('', job_list_create, name='job-list-create'),
]
