import init_django_orm  # noqa: F401
import json

from db.models import Race, Skill, Guild, Player


def main() -> None:
    with open("players.json", encoding="utf-8") as file:
        players = json.load(file)

    for nickname, data in players.items():
        race_data = data["race"]

        race, _ = Race.objects.get_or_create(
            name=race_data["name"],
            defaults={
                "description": race_data["description"]
            }
        )

        for skill_data in race_data["skills"]:
            Skill.objects.get_or_create(
                name=skill_data["name"],
                defaults={
                    "bonus": skill_data["bonus"],
                    "race": race
                }
            )

        guild = None

        if data.get("guild"):
            guild_data = data["guild"]

            guild, _ = Guild.objects.get_or_create(
                name=guild_data["name"],
                defaults={
                    "description": guild_data.get("description")
                }
            )

        Player.objects.get_or_create(
            nickname=nickname,
            defaults={
                "email": data["email"],
                "bio": data["bio"],
                "race": race,
                "guild": guild
            }
        )
