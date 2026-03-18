from django.shortcuts import render, get_object_or_404, redirect
from django.contrib.auth.decorators import login_required
from django.contrib import messages
from django.contrib.auth.models import User
from .models import Project, ProjectMembership, MediaFile, Comment
from .forms import ProjectForm, MediaFileForm, CommentForm, InvestmentRequestForm

@login_required
def project_list(request):
    user_projects = Project.objects.filter(memberships__user=request.user)
    published_projects = Project.objects.filter(is_published=True).exclude(memberships__user=request.user)
    projects = (user_projects | published_projects).distinct()
    return render(request, 'projects/project_list.html', {'projects': projects})

@login_required
def project_detail(request, pk):
    project = get_object_or_404(Project, pk=pk)
    if not project.is_published and not project.memberships.filter(user=request.user).exists() and project.created_by != request.user:
        messages.error(request, 'У вас нет доступа к этому проекту.')
        return redirect('project_list')
    media_files = project.media_files.all()
    comments = project.comments.all()
    if request.method == 'POST':
        if 'comment' in request.POST:
            form = CommentForm(request.POST)
            if form.is_valid():
                comment = form.save(commit=False)
                comment.author = request.user
                comment.project = project
                comment.save()
                messages.success(request, 'Комментарий добавлен.')
                return redirect('project_detail', pk=project.pk)
        elif 'invest' in request.POST:
            inv_form = InvestmentRequestForm(request.POST)
            if inv_form.is_valid():
                inv = inv_form.save(commit=False)
                inv.project = project
                inv.save()
                messages.success(request, 'Заявка отправлена автору.')
                return redirect('project_detail', pk=project.pk)
    else:
        form = CommentForm()
        inv_form = InvestmentRequestForm()
    return render(request, 'projects/project_detail.html', {
        'project': project,
        'media_files': media_files,
        'comments': comments,
        'form': form,
        'inv_form': inv_form,
    })

@login_required
def project_create(request):
    if request.method == 'POST':
        form = ProjectForm(request.POST)
        if form.is_valid():
            project = form.save(commit=False)
            project.created_by = request.user
            project.save()
            ProjectMembership.objects.create(user=request.user, project=project, role_in_project='Автор')
            messages.success(request, 'Проект создан!')
            return redirect('project_detail', pk=project.pk)
    else:
        form = ProjectForm()
    return render(request, 'projects/project_form.html', {'form': form, 'title': 'Создать проект'})

@login_required
def project_update(request, pk):
    project = get_object_or_404(Project, pk=pk)
    if project.created_by != request.user:
        messages.error(request, 'Только автор может редактировать проект.')
        return redirect('project_detail', pk=pk)
    if request.method == 'POST':
        form = ProjectForm(request.POST, instance=project)
        if form.is_valid():
            form.save()
            messages.success(request, 'Проект обновлён.')
            return redirect('project_detail', pk=project.pk)
    else:
        form = ProjectForm(instance=project)
    return render(request, 'projects/project_form.html', {'form': form, 'title': 'Редактировать проект'})

@login_required
def project_delete(request, pk):
    project = get_object_or_404(Project, pk=pk)
    if project.created_by != request.user:
        messages.error(request, 'Только автор может удалить проект.')
        return redirect('project_detail', pk=pk)
    if request.method == 'POST':
        project.delete()
        messages.success(request, 'Проект удалён.')
        return redirect('project_list')
    return render(request, 'projects/project_confirm_delete.html', {'project': project})

@login_required
def upload_file(request, project_pk):
    project = get_object_or_404(Project, pk=project_pk)
    if not project.memberships.filter(user=request.user).exists():
        messages.error(request, 'Вы не участник проекта.')
        return redirect('project_detail', pk=project_pk)
    if request.method == 'POST':
        form = MediaFileForm(request.POST, request.FILES)
        if form.is_valid():
            media = form.save(commit=False)
            media.project = project
            media.uploaded_by = request.user
            media.save()
            messages.success(request, 'Файл загружен.')
            return redirect('project_detail', pk=project_pk)
    else:
        form = MediaFileForm()
    return render(request, 'projects/upload_file.html', {'form': form, 'project': project})

@login_required
def add_member(request, project_pk):
    project = get_object_or_404(Project, pk=project_pk)
    if project.created_by != request.user:
        messages.error(request, 'Только автор может приглашать участников.')
        return redirect('project_detail', pk=project_pk)
    if request.method == 'POST':
        username = request.POST.get('username')
        role = request.POST.get('role')
        try:
            user = User.objects.get(username=username)
        except User.DoesNotExist:
            messages.error(request, 'Пользователь не найден.')
            return redirect('project_detail', pk=project_pk)
        if ProjectMembership.objects.filter(user=user, project=project).exists():
            messages.warning(request, 'Пользователь уже участник.')
        else:
            ProjectMembership.objects.create(user=user, project=project, role_in_project=role)
            messages.success(request, f'{username} добавлен в проект.')
        return redirect('project_detail', pk=project_pk)
    return redirect('project_detail', pk=project_pk)

@login_required
def publish_project(request, pk):
    project = get_object_or_404(Project, pk=pk)
    if project.created_by != request.user:
        messages.error(request, 'Только автор может публиковать проект.')
        return redirect('project_detail', pk=pk)
    project.is_published = True
    project.save()
    messages.success(request, 'Проект опубликован.')
    return redirect('project_detail', pk=pk)