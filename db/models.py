from django.db import models


class Race(models.Model):
    name = models.CharField(unique=True, max_length=255)
    description = models.TextField(blank=True)


class Skill(models.Model):
    name = models.CharField(unique=True, max_length=255)
    bonus = models.CharField(
        max_length=255,
        help_text="""
            This field describes what kind of bonus players can get from it.
            In other words, this is a description of the bonus.
        """
    )
    race = models.ForeignKey(
        Race, on_delete=models.CASCADE, related_name="skills"
    )


class Guild(models.Model):
    name = models.CharField(unique=True, max_length=255)
    description = models.TextField(null=True)


class Player(models.Model):
    nickname = models.CharField(unique=True, max_length=255)
    email = models.EmailField(unique=False, max_length=255)
    bio = models.CharField(
        max_length=255,
        help_text="""
        It stores a short description provided by a user about himself/herself
        """
    )
    race = models.ForeignKey(
        Race, on_delete=models.CASCADE, related_name="players"
    )
    guild = models.ForeignKey(
        Guild, on_delete=models.SET_NULL, related_name="players", null=True
    )
    created_at = models.DateTimeField(auto_now_add=True)
