
from django.urls import path

from .views import job_detail


urlpatterns = [

        path('<int:pk>/', job_detail, name='job-detail'),

]
