
from rest_framework import serializers
from .models import Job


class JobSerializer(serializers.ModelSerializer):

    employer_username = serializers.CharField(
        source='employer.username',
        read_only=True
    )

    class Meta:
        model = Job

        fields = [
            'id',
            'title',
            'company',
            'location',
            'description',
            'requirements',
            'salary',
            'job_type',
            'application_deadline',
            'employer',
            'employer_username',
            'is_active',
            'created_at',
            'updated_at'
        ]

        read_only_fields = [
            'id',
            'employer',
            'employer_username',
            'created_at',
            'updated_at'
        ]

from rest_framework import serializers
from .models import Job, JobApplication


class JobApplicationSerializer(serializers.ModelSerializer):

    applicant_username = serializers.CharField(
        source='applicant.username',
        read_only=True
    )

    job_title = serializers.CharField(
        source='job.title',
        read_only=True
    )

    class Meta:
        model = JobApplication

        fields = [
            'id',
            'job',
            'job_title',
            'applicant',
            'applicant_username',
            'cover_letter',
            'status',
            'applied_at',
            'updated_at'
        ]

        read_only_fields = [
            'id',
            'applicant',
            'applicant_username',
            'job_title',
            'status',
            'applied_at',
            'updated_at'
        ]
