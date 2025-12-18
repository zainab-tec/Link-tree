from django.contrib import admin
from .models import Profile, Link, Template

class LinkInline(admin.TabularInline):
    model = Link
    extra = 0

@admin.register(Profile)
class ProfileAdmin(admin.ModelAdmin):
    list_display = ('id','user','title','slug','template','updated_at')
    inlines = [LinkInline]

@admin.register(Template)
class TemplateAdmin(admin.ModelAdmin):
    list_display = ('id','name')
