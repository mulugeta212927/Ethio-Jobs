
from rest_framework.decorators import api_view, permission_classes
from rest_framework.permissions import IsAuthenticated
from rest_framework.response import Response
from rest_framework import status

from .models import Job
from .serializers import JobSerializer
from .permissions import IsEmployer, IsJobOwner
from .models import Job, JobApplication
from .serializers import JobSerializer, JobApplicationSerializer

@api_view(['GET', 'PUT', 'PATCH', 'DELETE'])
@permission_classes([IsAuthenticated])
def job_detail(request, pk):

    try:
        job = Job.objects.get(pk=pk)
    except Job.DoesNotExist:
        return Response(
            {'error': 'Job not found'},
            status=status.HTTP_404_NOT_FOUND
        )

    if not request.user.role == 'employer':
        return Response(
            {'error': 'Only employers can access this action'},
            status=status.HTTP_403_FORBIDDEN
        )

    if not IsJobOwner().has_object_permission(request, None, job):
        return Response(
            {'error': 'You cannot access another employer\'s job'},
            status=status.HTTP_403_FORBIDDEN
        )

    if request.method == 'GET':
        serializer = JobSerializer(job)
        return Response(serializer.data)

    elif request.method in ['PUT', 'PATCH']:
        serializer = JobSerializer(
            job,
            data=request.data,
            partial=(request.method == 'PATCH')
        )

        if serializer.is_valid():
            serializer.save()
            return Response(serializer.data)

        return Response(
            serializer.errors,
            status=status.HTTP_400_BAD_REQUEST
        )

    elif request.method == 'DELETE':
        job.delete()

        return Response(
            {'message': 'Job deleted successfully'},
            status=status.HTTP_200_OK
        )

@api_view(['POST'])
@permission_classes([IsAuthenticated])
def apply_for_job(request, pk):

    if request.user.role != 'job_seeker':
        return Response(
            {'error': 'Only job seekers can apply for jobs'},
            status=status.HTTP_403_FORBIDDEN
        )

    try:
        job = Job.objects.get(pk=pk, is_active=True)
    except Job.DoesNotExist:
        return Response(
            {'error': 'Job not found or inactive'},
            status=status.HTTP_404_NOT_FOUND
        )

    if JobApplication.objects.filter(
        job=job,
        applicant=request.user
    ).exists():

        return Response(
            {'error': 'You have already applied for this job'},
            status=status.HTTP_400_BAD_REQUEST
        )

    serializer = JobApplicationSerializer(data=request.data)

    if serializer.is_valid():

        application = serializer.save(
            job=job,
            applicant=request.user
        )

        return Response(
            JobApplicationSerializer(application).data,
            status=status.HTTP_201_CREATED
        )

    return Response(
        serializer.errors,
        status=status.HTTP_400_BAD_REQUEST
    )

@api_view(['GET'])
@permission_classes([IsAuthenticated])
def employer_applications(request):

    if request.user.role != 'employer':
        return Response(
            {'error': 'Only employers can view applications'},
            status=status.HTTP_403_FORBIDDEN
        )

    applications = JobApplication.objects.filter(
        job__employer=request.user
    ).order_by('-applied_at')

    serializer = JobApplicationSerializer(
        applications,
        many=True
    )

    return Response(
        serializer.data,
        status=status.HTTP_200_OK
    )

@api_view(['PATCH'])
@permission_classes([IsAuthenticated])
def update_application_status(request, pk):

    if request.user.role != 'employer':
        return Response(
            {'error': 'Only employers can update applications'},
            status=status.HTTP_403_FORBIDDEN
        )

    try:
        application = JobApplication.objects.get(
            pk=pk,
            job__employer=request.user
        )
    except JobApplication.DoesNotExist:
        return Response(
            {'error': 'Application not found'},
            status=status.HTTP_404_NOT_FOUND
        )

    new_status = request.data.get('status')

    if new_status not in ['accepted', 'rejected']:
        return Response(
            {'error': 'Status must be accepted or rejected'},
            status=status.HTTP_400_BAD_REQUEST
        )

    application.status = new_status
    application.save()

    serializer = JobApplicationSerializer(application)

    return Response(
        serializer.data,
        status=status.HTTP_200_OK
    )

@api_view(['GET'])
@permission_classes([IsAuthenticated])
def my_applications(request):

    if request.user.role != 'job_seeker':
        return Response(
            {'error': 'Only job seekers can view their applications'},
            status=status.HTTP_403_FORBIDDEN
        )

    applications = JobApplication.objects.filter(
        applicant=request.user
    ).order_by('-applied_at')

    serializer = JobApplicationSerializer(
        applications,
        many=True
    )

    return Response(
        serializer.data,
        status=status.HTTP_200_OK
    )
