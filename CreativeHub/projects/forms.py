from django import forms
from .models import Project, MediaFile, Comment, InvestmentRequest

class ProjectForm(forms.ModelForm):
    class Meta:
        model = Project
        fields = ['title', 'description', 'goal', 'needed_competencies']
        labels = {
            'title': 'Название',
            'description': 'Описание',
            'goal': 'Цель проекта',
            'needed_competencies': 'Необходимые компетенции',
        }

class MediaFileForm(forms.ModelForm):
    class Meta:
        model = MediaFile
        fields = ['file', 'description']
        labels = {
            'file': 'Файл',
            'description': 'Описание',
        }

class CommentForm(forms.ModelForm):
    class Meta:
        model = Comment
        fields = ['text']
        labels = {'text': ''}
        widgets = {'text': forms.Textarea(attrs={'rows': 3, 'placeholder': 'Ваш комментарий...'})}

class InvestmentRequestForm(forms.ModelForm):
    class Meta:
        model = InvestmentRequest
        fields = ['investor_name', 'message', 'contact_info']
        labels = {
            'investor_name': 'Ваше имя',
            'message': 'Сообщение',
            'contact_info': 'Контакты (email/телефон)',
        }