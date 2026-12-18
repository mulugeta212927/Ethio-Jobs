
from datetime import date

from django.db.models import Q

from rest_framework.decorators import api_view, permission_classes
from rest_framework.permissions import IsAuthenticated
from rest_framework.response import Response
from rest_framework import status

from .models import Job, JobApplication
from .serializers import JobSerializer, JobApplicationSerializer
from .permissions import IsJobOwner
from .pagination import JobPagination


# 1. LIST, SEARCH, FILTER, SORT AND CREATE JOBS
@api_view(['GET', 'POST'])
def job_list_create(request):

    # GET: RETRIEVE JOBS
    if request.method == 'GET':

        jobs = Job.objects.filter(is_active=True)

        # SEARCH BY JOB TITLE OR COMPANY
        search = request.query_params.get('search')

        if search:
            jobs = jobs.filter(
                Q(title__icontains=search) |
                Q(company__icontains=search)
            )

        # FILTER BY LOCATION
        location = request.query_params.get('location')

        if location:
            jobs = jobs.filter(
                location__icontains=location
            )

        # FILTER BY JOB TYPE
        job_type = request.query_params.get('job_type')

        if job_type:
            jobs = jobs.filter(job_type=job_type)

        # SORT JOBS
        ordering = request.query_params.get(
            'ordering',
            '-created_at'
        )

        allowed_ordering = [
            'created_at',
            '-created_at',
            'title',
            '-title',
            'company',
            '-company',
        ]

        if ordering in allowed_ordering:
            jobs = jobs.order_by(ordering)

        # PAGINATION
        paginator = JobPagination()

        page = paginator.paginate_queryset(jobs, request)

        serializer = JobSerializer(page, many=True)

        return paginator.get_paginated_response(serializer.data)

    # POST: CREATE A NEW JOB
    elif request.method == 'POST':

        if not request.user.is_authenticated:
            return Response(
                {'error': 'Authentication required'},
                status=status.HTTP_401_UNAUTHORIZED
            )

        if request.user.role != 'employer':
            return Response(
                {'error': 'Only employers can publish jobs'},
                status=status.HTTP_403_FORBIDDEN
            )

        serializer = JobSerializer(data=request.data)

        if serializer.is_valid():

            serializer.save(employer=request.user)

            return Response(
                serializer.data,
                status=status.HTTP_201_CREATED
            )

        return Response(
            serializer.errors,
            status=status.HTTP_400_BAD_REQUEST
        )


# 2. RETRIEVE, UPDATE AND DELETE A JOB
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

    if request.user.role != 'employer':
        return Response(
            {'error': 'Only employers can access this action'},
            status=status.HTTP_403_FORBIDDEN
        )

    if not IsJobOwner().has_object_permission(request, None, job):
        return Response(
            {'error': "You cannot access another employer's job"},
            status=status.HTTP_403_FORBIDDEN
        )

    # RETRIEVE JOB
    if request.method == 'GET':

        serializer = JobSerializer(job)

        return Response(serializer.data)

    # UPDATE JOB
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

    # DELETE JOB
    elif request.method == 'DELETE':

        job.delete()

        return Response(
            {'message': 'Job deleted successfully'},
            status=status.HTTP_200_OK
        )


# 3. APPLY FOR A JOB
@api_view(['POST'])
@permission_classes([IsAuthenticated])
def apply_for_job(request, pk):

    # CHECK USER ROLE
    if request.user.role != 'job_seeker':
        return Response(
            {'error': 'Only job seekers can apply for jobs'},
            status=status.HTTP_403_FORBIDDEN
        )

    # GET ACTIVE JOB
    try:
        job = Job.objects.get(pk=pk, is_active=True)

    except Job.DoesNotExist:
        return Response(
            {'error': 'Job not found or inactive'},
            status=status.HTTP_404_NOT_FOUND
        )

    # PREVENT EMPLOYER FROM APPLYING TO OWN JOB
    if job.employer == request.user:
        return Response(
            {'error': 'You cannot apply for your own job'},
            status=status.HTTP_403_FORBIDDEN
        )

    # CHECK APPLICATION DEADLINE
    if job.application_deadline < date.today():
        return Response(
            {'error': 'The application deadline has passed.'},
            status=status.HTTP_400_BAD_REQUEST
        )

    # CHECK DUPLICATE APPLICATION
    if JobApplication.objects.filter(
        job=job,
        applicant=request.user
    ).exists():

        return Response(
            {'error': 'You have already applied for this job'},
            status=status.HTTP_400_BAD_REQUEST
        )

    # VALIDATE APPLICATION DATA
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


# 4. EMPLOYER VIEW APPLICATIONS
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


# 5. ACCEPT OR REJECT APPLICATION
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


# 6. JOB SEEKER VIEW APPLICATION HISTORY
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


# 7. EMPLOYER JOB MANAGEMENT DASHBOARD
@api_view(['GET'])
@permission_classes([IsAuthenticated])
def employer_jobs(request):

    # CHECK USER ROLE
    if request.user.role != 'employer':
        return Response(
            {'error': 'Only employers can view their jobs'},
            status=status.HTTP_403_FORBIDDEN
        )

    # GET JOBS POSTED BY THE LOGGED-IN EMPLOYER
    jobs = Job.objects.filter(
        employer=request.user
    ).order_by('-created_at')

    # SERIALIZE JOBS
    serializer = JobSerializer(
        jobs,
        many=True
    )

    return Response(
        serializer.data,
        status=status.HTTP_200_OK
    )
