
from django.urls import path

from .views import job_detail,apply_for_job,employer_applications,update_application_status,my_applications,job_list_create


urlpatterns = [

        path('<int:pk>/', job_detail, name='job-detail'),
            path('<int:pk>/apply/', apply_for_job, name='apply-for-job'),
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
path(
    'my-applications/',
    my_applications,
    name='my-applications'
),
    path('', job_list_create, name='job-list-create'),

]
