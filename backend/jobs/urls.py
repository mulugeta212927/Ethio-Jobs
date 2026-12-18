
from django.urls import path

from .views import (
    job_list_create,
    job_detail,
    apply_for_job,
    employer_applications,
    update_application_status,
    my_applications,
    employer_jobs,
)

urlpatterns = [
    path('', job_list_create, name='job-list-create'),
    path('<int:pk>/', job_detail, name='job-detail'),
    path('<int:pk>/apply/', apply_for_job, name='apply-for-job'),

    path(
        'employer/jobs/',
        employer_jobs,
        name='employer-jobs'
    ),

    path(
        'employer/applications/',
        employer_applications,
        name='employer-applications'
    ),

    path(
        'applications/<int:pk>/status/',
        update_application_status,
        name='update-application-status'
    ),

    path('my-applications/', my_applications, name='my-applications'),
]
