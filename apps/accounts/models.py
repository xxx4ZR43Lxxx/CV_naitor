from django.contrib.auth.models import AbstractUser


class User(AbstractUser):
    """Custom user model reserved for per-installation account features."""

    class Meta(AbstractUser.Meta):
        abstract = False
        verbose_name = "usuario"
        verbose_name_plural = "usuarios"
