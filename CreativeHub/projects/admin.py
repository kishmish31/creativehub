from django.contrib import admin
from .models import Project, ProjectMembership, MediaFile, Comment, InvestmentRequest

@admin.register(Project)
class ProjectAdmin(admin.ModelAdmin):
    list_display = ['title', 'created_by', 'created_at', 'is_published']

@admin.register(ProjectMembership)
class ProjectMembershipAdmin(admin.ModelAdmin):
    list_display = ['user', 'project', 'role_in_project']

@admin.register(MediaFile)
class MediaFileAdmin(admin.ModelAdmin):
    list_display = ['project', 'uploaded_by', 'uploaded_at']

@admin.register(Comment)
class CommentAdmin(admin.ModelAdmin):
    list_display = ['author', 'created_at', 'project', 'mediafile']

@admin.register(InvestmentRequest)
class InvestmentRequestAdmin(admin.ModelAdmin):
    list_display = ['project', 'investor_name', 'created_at']