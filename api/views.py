from rest_framework import viewsets, permissions, status
from rest_framework.response import Response
from .models import TrialApplication, Feature, Program, Coach, Hero
from .serializers import (
    TrialApplicationSerializer,
    FeatureSerializer,
    ProgramSerializer,
    CoachSerializer,
    HeroSerializer
)

class TrialApplicationViewSet(viewsets.ModelViewSet):
    """
    API endpoint that allows Trial Applications to be viewed or edited.
    Allows unauthenticated POST requests from the frontend form.
    Requires authentication (JWT/Superadmin) for GET, PUT, PATCH, DELETE.
    """
    queryset = TrialApplication.objects.all().order_by('-created_at')
    serializer_class = TrialApplicationSerializer

    def get_permissions(self):
        if self.action in ['create']:
            # Anyone can submit the Join form
            return [permissions.AllowAny()]
        # Only admins can view, update, delete
        return [permissions.IsAuthenticated()]


class FeatureViewSet(viewsets.ReadOnlyModelViewSet):
    """
    Returns the dynamic features for the landing page.
    """
    queryset = Feature.objects.all().order_by('order')
    serializer_class = FeatureSerializer
    permission_classes = [permissions.AllowAny]


class ProgramViewSet(viewsets.ReadOnlyModelViewSet):
    """
    Returns the dynamic programs and their sub-items.
    """
    queryset = Program.objects.all().order_by('order')
    serializer_class = ProgramSerializer
    permission_classes = [permissions.AllowAny]


class CoachViewSet(viewsets.ReadOnlyModelViewSet):
    """
    Returns coach profiles and their achievements.
    """
    queryset = Coach.objects.all()
    serializer_class = CoachSerializer
    permission_classes = [permissions.AllowAny]

class HeroViewSet(viewsets.ReadOnlyModelViewSet):
    """
    Returns hero section content.
    """
    queryset = Hero.objects.all()
    serializer_class = HeroSerializer
    permission_classes = [permissions.AllowAny]
