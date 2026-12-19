from django.urls import path, include
from rest_framework.routers import DefaultRouter
from .views import (
    TrialApplicationViewSet,
    FeatureViewSet,
    ProgramViewSet,
    CoachViewSet,
    HeroViewSet
)

router = DefaultRouter()
router.register(r'applications', TrialApplicationViewSet, basename='application')
router.register(r'features', FeatureViewSet, basename='feature')
router.register(r'programs', ProgramViewSet, basename='program')
router.register(r'coaches', CoachViewSet, basename='coach')
router.register(r'hero', HeroViewSet, basename='hero')

urlpatterns = [
    path('', include(router.urls)),
]
