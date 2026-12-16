import init_django_orm  # noqa: F401
import json

from typing import Literal

from db.models import Race, Skill, Player, Guild


def read_file(file_name: str) -> dict:
    with open(file_name, "r", encoding="utf-8") as file:
        data = json.load(file)
    return data


def get_or_create_skills(race_data: dict, race: Race) -> list[Skill]:
    skills = []
    for skill_obj in race_data["skills"]:
        skill = Skill.objects.get_or_create(
            name=skill_obj["name"],
            bonus=skill_obj["bonus"],
            race=race
        )[0]

        skills.append(skill)
    return skills


def get_or_create_guild_or_race_with_skills(
    player_data: dict, field: Literal["guild", "race"], my_type: Guild | Race
) -> Guild | Race:
    object_field = None
    if player_data[field] is not None:
        object_field = my_type.objects.get_or_create(
            name=player_data[field]["name"]
        )[0]
        description = player_data[field]["description"]
        if description is not None:
            object_field.description = description
            object_field.save()

        if field == "race":
            skills = get_or_create_skills(player_data["race"], object_field)
            object_field.skills.set(skills)

    return object_field


def main() -> None:
    players_json = read_file("players.json")
    for player_nickname, player_data in players_json.items():
        player_dict = {
            "nickname": player_nickname,
            "email": player_data["email"],
            "bio": player_data["bio"]
        }

        player_dict["guild"] = get_or_create_guild_or_race_with_skills(
            player_data, "guild", Guild
        )

        player_dict["race"] = get_or_create_guild_or_race_with_skills(
            player_data, "race", Race
        )

        Player.objects.create(**player_dict)


if __name__ == "__main__":
    main()
