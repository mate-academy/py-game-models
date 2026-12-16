import init_django_orm  # noqa: F401

import json

from db.models import Race, Skill, Player, Guild


def main() -> None:
    with open("players.json", "r") as file:
        players_file = json.load(file)
    for key, value in players_file.items():
        race, _ = Race.objects.get_or_create(
            name=value["race"]["name"],
            defaults={"description": value["race"]["description"]}
        )
        for skill_obj in value["race"]["skills"]:
            Skill.objects.get_or_create(
                name=skill_obj["name"],
                defaults={"bonus": skill_obj["bonus"],
                          "race": race}
            )
        guild_data = value.get("guild")
        if guild_data:
            guild, _ = Guild.objects.get_or_create(
                name=guild_data["name"],
                defaults={"description": guild_data["description"]}
            )
        else:
            guild = None
        Player.objects.create(
            nickname=key,
            email=value["email"],
            bio=value["bio"],
            race=race,
            guild=guild
        )


if __name__ == "__main__":
    main()
