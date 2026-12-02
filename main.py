
import init_django_orm  # noqa: F401
import json
from db.models import Race, Skill, Player, Guild


def main() -> None:
    with open("players.json", "r") as file:
        players = json.load(file)

    for nickname, player_data in players.items():
        race_data = player_data.get("race")

        race, _ = Race.objects.get_or_create(
            name=race_data.get("name"),
            defaults={"description": race_data.get("description")},
        )

        for skill_data in race_data.get("skills", []):
            Skill.objects.get_or_create(
                name=skill_data.get("name"),
                defaults={
                    "bonus": skill_data.get("bonus"),
                    "race": race,
                },
            )

        guild_data = player_data.get("guild")
        guild_name = guild_data.get("name") if guild_data else None
        guild_description = (
            guild_data.get("description") if guild_data else None
        )

        guild = (
            Guild.objects.get_or_create(
                name=guild_name,
                defaults={"description": guild_description},
            )[0]
            if guild_name else None
        )

        Player.objects.get_or_create(
            nickname=nickname,
            defaults={
                "email": player_data.get("email"),
                "bio": player_data.get("bio"),
                "race": race,
                "guild": guild,
            },
        )


if __name__ == "__main__":
    main()
