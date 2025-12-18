from django.urls import path, include
from rest_framework.routers import DefaultRouter
from .views import (
    ProfileViewSet,
    TemplateViewSet,
    PublicProfileView,
    PublicProfilePreviewView,
    template_fields,
)

router = DefaultRouter()
router.register(r'profiles', ProfileViewSet, basename='profiles')
router.register(r'templates', TemplateViewSet, basename='templates')

urlpatterns = [
    path('', include(router.urls)),
    path('templates/<int:template_id>/fields/', template_fields, name='template-fields'),
    path('public/<slug:slug>/', PublicProfileView.as_view(), name='public-profile'),
    path('profiles/preview/<slug:slug>/', PublicProfilePreviewView.as_view(), name='profile-preview'),
]
