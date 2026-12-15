from django.db import models


class Race(models.Model):
    name = models.CharField(unique=True,  max_length=255)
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
    race = models.ForeignKey(Race, on_delete=CASCADE, related_name="skills")


class Guild(models.Model):
    name = models.CharField(unique=True, max_length=255)
    description = models.TextField(null=True)