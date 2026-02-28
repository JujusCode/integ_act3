from rest_framework import viewsets
from .models import Record
from .serializers import RecordSerializer

# This is the "RecordViewSet" the error is looking for
class RecordViewSet(viewsets.ModelViewSet):
    queryset = Record.objects.all()
    serializer_class = RecordSerializer