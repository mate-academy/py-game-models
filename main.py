
import json

from app.models import Race, Skill, Guild, Player


def main():
    with open("players.json", encoding="utf-8") as file:
        players = json.load(file)

    for player_data in players:
        race_data = player_data["race"]
        guild_data = player_data["guild"]

        race, _ = Race.objects.get_or_create(
            name=race_data["name"],
            defaults={
                "description": race_data.get("description", "")
            }
        )

        guild, _ = Guild.objects.get_or_create(
            name=guild_data["name"],
            defaults={
                "description": guild_data.get("description")
            }
        )

        for skill_data in race_data.get("skills", []):
            Skill.objects.get_or_create(
                name=skill_data["name"],
                defaults={
                    "bonus": skill_data["bonus"],
                    "race": race
                }
            )

        Player.objects.create(
            nickname=player_data["nickname"],
            email=player_data["email"],
            bio=player_data["bio"],
            race=race,
            guild=guild
        )


if __name__ == "__main__":
    main()
