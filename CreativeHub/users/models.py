from django.db import models
from django.contrib.auth.models import User
from django.db.models.signals import post_save
from django.dispatch import receiver

class Profile(models.Model):
    user = models.OneToOneField(User, on_delete=models.CASCADE, related_name='profile')
    bio = models.TextField(verbose_name="О себе", blank=True)
    specialization = models.CharField(max_length=100, verbose_name="Специализация", blank=True)
    portfolio_url = models.URLField(verbose_name="Ссылка на портфолио", blank=True)
    avatar = models.ImageField(upload_to='avatars/', verbose_name="Аватар", blank=True, null=True)

    def __str__(self):
        return f"Профиль {self.user.username}"

@receiver(post_save, sender=User)
def create_user_profile(sender, instance, created, **kwargs):
    if created:
        Profile.objects.create(user=instance)

@receiver(post_save, sender=User)
def save_user_profile(sender, instance, **kwargs):
    instance.profile.save()