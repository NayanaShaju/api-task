from rest_framework.response import Response
from rest_framework.decorators import api_view
from rest_framework import status
from .serializers import taskserializers
from . models import tasks
# Create your views here.

@api_view(['POST'])
def post_task(request):
    serializers=taskserializers(data=request.data)
    if serializers.is_valid():
        serializers.save()
        return Response(serializers.errors,status=status.HTTP_201_CREATED)
    return Response(serializers.errors,status=status.HTTP_400_BAD_REQUEST)

@api_view(['GET'])
def get_task(request):
    task=tasks.objects.all()
    serializers=taskserializers(task,many=True)
    return Response(serializers.data)

@api_view(['PUT'])
def put_task(request,id):
    task=tasks.objects.get(id=id)
    serializers=taskserializers(task,data=request.data)
    if serializers.is_valid():
        serializers.save()
        return Response(serializers.data)
    return Response(serializers.errors)

@api_view(['PATCH'])
def patch_task(request,id):
    task=tasks.objects.get(id=id)
    serializers=taskserializers(task,data=request.data,partial=True)
    if serializers.is_valid():
        serializers.save()
        return Response(serializers.data)
    return Response(serializers.errors)

@api_view(['DELETE'])
def del_task(request,id):
    task=tasks.objects.get(id=id)
    task.delete()
    return Response({"message":"delete"})
