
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
