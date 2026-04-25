from rest_framework.viewsets import ModelViewSet
from rest_framework.permissions import BasePermission, IsAuthenticated, IsAdminUser
from .models import StudentRecord
from .serializers import StudentRecordSerializer

class IsAdminOrFaculty(BasePermission):
    """Custom permission to only allow Admins or Faculty to update."""
    def has_permission(self, request, view):
        return request.user.groups.filter(name__in=['Admin', 'Faculty']).exists()

class StudentRecordViewSet(ModelViewSet):
    serializer_class = StudentRecordSerializer
    
    # 1. Filter the data based on the user requesting it
    def get_queryset(self):
        user = self.request.user
        if user.is_staff or user.groups.filter(name__in=['Admin', 'Faculty']).exists():
            return StudentRecord.objects.all() # Admins/Faculty see everything
        return StudentRecord.objects.filter(owner=user) # Students see only their own

    # 2. Restrict actions based on user roles
    def get_permissions(self):
        if self.action in ['create', 'destroy']:
            permission_classes = [IsAdminUser] # Only Django staff/admins
        elif self.action in ['update', 'partial_update']:
            permission_classes = [IsAdminOrFaculty] # Admins and Faculty
        else:
            permission_classes = [IsAuthenticated] # Everyone logged in can view (filtered by get_queryset)
        
        return [permission() for permission in permission_classes]