from django.conf import settings
from django.db import models
from django.utils.text import slugify
import uuid

class Template(models.Model):
    # small table to store templates you ship (optional)
    name = models.CharField(max_length=120)
    description = models.TextField(blank=True)
    preview = models.ImageField(upload_to='templates/previews/', blank=True, null=True)

    def __str__(self):
        return self.name

class Profile(models.Model):
    user = models.ForeignKey(settings.AUTH_USER_MODEL, on_delete=models.CASCADE, related_name="profiles")
    template = models.ForeignKey(Template, on_delete=models.SET_NULL, null=True, blank=True)
    title = models.CharField(max_length=255)
    description = models.TextField(blank=True)
    image = models.ImageField(upload_to='profiles/', blank=True, null=True)
    slug = models.SlugField(unique=True, blank=True)
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    def save(self, *args, **kwargs):
        if not self.slug:
            base = slugify(getattr(self.user, 'username', str(self.user.id)))
            unique = uuid.uuid4().hex[:6]
            self.slug = f"{base}-{unique}"
        super().save(*args, **kwargs)

    def __str__(self):
        return f"{self.user} - {self.title}"

class Link(models.Model):
    profile = models.ForeignKey(Profile, on_delete=models.CASCADE, related_name='links')
    label = models.CharField(max_length=100)
    url = models.URLField()
    icon = models.CharField(max_length=100, blank=True)  # optional name for icon
    order = models.PositiveIntegerField(default=0)

    class Meta:
        ordering = ['order']

    def __str__(self):
        return f"{self.label} ({self.profile})"
