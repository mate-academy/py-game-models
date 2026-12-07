import json
from pathlib import Path

import init_django_orm  # noqa: F401
from db.models import Guild, Player, Race, Skill


def main() -> None:
    players_path = Path(__file__).resolve().parent / "players.json"
    with players_path.open("r", encoding="utf-8") as file:
        players_data = json.load(file)

    for nickname, data in players_data.items():
        race_info = data["race"]
        if isinstance(race_info, dict):
            race, _ = Race.objects.get_or_create(
                name=race_info["name"],
                defaults={"description": race_info.get("description", "")},
            )
        else:
            race, _ = Race.objects.get_or_create(name=race_info)

        for skill_info in data.get("skills", []):
            if isinstance(skill_info, dict):
                Skill.objects.get_or_create(
                    name=skill_info["name"],
                    defaults={
                        "bonus": skill_info.get("bonus", ""),
                        "race": race,
                    },
                )
            else:
                Skill.objects.get_or_create(
                    name=skill_info,
                    defaults={"bonus": "", "race": race},
                )

        guild_info = data.get("guild")
        guild = None
        if guild_info:
            if isinstance(guild_info, dict):
                guild, _ = Guild.objects.get_or_create(
                    name=guild_info["name"],
                    defaults={"description": guild_info.get("description")},
                )
            else:
                guild, _ = Guild.objects.get_or_create(name=guild_info)

        Player.objects.get_or_create(
            nickname=nickname,
            defaults={
                "email": data["email"],
                "bio": data.get("bio", ""),
                "race": race,
                "guild": guild,
            },
        )


if __name__ == "__main__":
    main()
