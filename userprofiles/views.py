from rest_framework import viewsets, permissions, generics
from rest_framework.exceptions import ValidationError
from .models import Profile, Template
from .serializers import ProfileSerializer, TemplateSerializer
from django.shortcuts import get_object_or_404
from rest_framework.decorators import api_view
from rest_framework.response import Response

# Templates view (publicly readable)
class TemplateViewSet(viewsets.ReadOnlyModelViewSet):
    queryset = Template.objects.all()
    serializer_class = TemplateSerializer
    permission_classes = [permissions.AllowAny]

# Profiles (only logged-in user's profiles)
class ProfileViewSet(viewsets.ModelViewSet):
    serializer_class = ProfileSerializer
    permission_classes = [permissions.IsAuthenticated]

    def get_queryset(self):
        return Profile.objects.filter(user=self.request.user).order_by('-updated_at')

    def perform_create(self, serializer):
        user = self.request.user
        if Profile.objects.filter(user=user).count() >= 20:
            raise ValidationError("Max 20 profiles.")
        serializer.save(user=user)

# Public profile view (anyone can see)
class PublicProfileView(generics.RetrieveAPIView):
    queryset = Profile.objects.select_related('template').prefetch_related('links').all()
    serializer_class = ProfileSerializer
    lookup_field = 'slug'
    permission_classes = [permissions.AllowAny]

# Public profile preview (used for "Preview" button — also public)
class PublicProfilePreviewView(generics.RetrieveAPIView):
    queryset = Profile.objects.select_related('template').prefetch_related('links').all()
    serializer_class = ProfileSerializer
    lookup_field = 'slug'
    permission_classes = [permissions.AllowAny]

# Template fields endpoint (for dynamic templates, if needed)
@api_view(['GET'])
def template_fields(request, template_id):
    template = get_object_or_404(Template, id=template_id)
    
    if template.name == "LinkInBioTemplate":
        fields = [
            {"name": "popup1_title", "type": "text"},
            {"name": "popup1_link", "type": "url"},
            {"name": "popup2_title", "type": "text"},
            {"name": "popup2_link", "type": "url"},
            {"name": "popup3_title", "type": "text"},
            {"name": "popup3_link", "type": "url"},
        ]
    else:
        fields = []
    
    return Response({
        "template_name": template.name,
        "fields": fields
    })
