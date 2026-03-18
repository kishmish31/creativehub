from django.db import models
from django.contrib.auth.models import User

class Project(models.Model):
    title = models.CharField(max_length=200, verbose_name="Название")
    description = models.TextField(verbose_name="Описание")
    goal = models.TextField(verbose_name="Цель проекта")
    needed_competencies = models.TextField(verbose_name="Необходимые компетенции")
    created_by = models.ForeignKey(User, on_delete=models.CASCADE, related_name='owned_projects')
    created_at = models.DateTimeField(auto_now_add=True)
    is_published = models.BooleanField(default=False, verbose_name="Опубликован")

    def __str__(self):
        return self.title

class ProjectMembership(models.Model):
    user = models.ForeignKey(User, on_delete=models.CASCADE)
    project = models.ForeignKey(Project, on_delete=models.CASCADE, related_name='memberships')
    role_in_project = models.CharField(max_length=100, verbose_name="Роль в проекте")
    joined_at = models.DateTimeField(auto_now_add=True)

    class Meta:
        unique_together = ('user', 'project')

    def __str__(self):
        return f"{self.user.username} - {self.project.title}"

class MediaFile(models.Model):
    project = models.ForeignKey(Project, on_delete=models.CASCADE, related_name='media_files')
    uploaded_by = models.ForeignKey(User, on_delete=models.SET_NULL, null=True)
    file = models.FileField(upload_to='project_files/%Y/%m/%d/')
    description = models.CharField(max_length=255, blank=True)
    uploaded_at = models.DateTimeField(auto_now_add=True)
    version = models.IntegerField(default=1)

    def __str__(self):
        return f"{self.project.title} - {self.file.name}"

class Comment(models.Model):
    author = models.ForeignKey(User, on_delete=models.CASCADE)
    project = models.ForeignKey(Project, on_delete=models.CASCADE, null=True, blank=True, related_name='comments')
    mediafile = models.ForeignKey(MediaFile, on_delete=models.CASCADE, null=True, blank=True, related_name='comments')
    text = models.TextField()
    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f"Комментарий от {self.author.username}"

class InvestmentRequest(models.Model):
    project = models.ForeignKey(Project, on_delete=models.CASCADE, related_name='investment_requests')
    investor_name = models.CharField(max_length=100)
    message = models.TextField()
    contact_info = models.CharField(max_length=200)
    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f"Заявка от {self.investor_name} на {self.project.title}"