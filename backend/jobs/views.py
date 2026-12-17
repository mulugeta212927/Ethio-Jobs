
from rest_framework.decorators import api_view, permission_classes
from rest_framework.permissions import IsAuthenticated
from rest_framework.response import Response
from rest_framework import status

from .models import Job
from .serializers import JobSerializer
from .permissions import IsEmployer, IsJobOwner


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
