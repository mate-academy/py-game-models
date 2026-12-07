import json
import init_django_orm  # noqa: F401

from db.models import Race, Skill, Player, Guild


def main() -> None:
    with open("players.json", "r") as file:
        players = json.load(file)
    for key, value in players.items():
        race_obj = Race.objects.get_or_create(
            name=value["race"]["name"],
            defaults={"description" : value["race"]["description"]}
        )[0]
        for skill_obj in value["race"]["skills"]:
            skill_obj = Skill.objects.get_or_create(
                name=skill_obj["name"],
                defaults={
                    "bonus": skill_obj["bonus"],
                    "race": race_obj
                },
            )[0]
        guild_info = value.get("guild")
        if guild_info:
            guild_obj = Guild.objects.get_or_create(
                name=guild_info["name"],
                defaults={"description" : guild_info["description"]}
            )[0]
        else:
            guild_obj = None
        Player.objects.get_or_create(
            nickname=key,
            defaults={
                "email": value["email"],
                "bio": value["bio"],
                "race" : race_obj,
                "guild" : guild_obj,
            }
        )


if __name__ == "__main__":
    main()
