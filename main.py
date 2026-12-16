import init_django_orm  # noqa: F401
import json

from db.models import Race, Skill, Player, Guild


def read_file(file_name: str) -> Dict:
    with open(file_name, "r", encoding="utf-8") as file:
        data = json.load(file)
    return data


def get_or_create_guild_or_race(
    player_data: dict, field: "guild" | "race", type: Guild | Race
) -> Guild | Race:
    object_field = None
    if player_data[field] is not None:
        object_field = type.objects.get_or_create(
            name=player_data[field]["name"]
        )[0]
        description = player_data[field]["description"]
        if description is not None:
            object_field.description = description
            object_field.save()
    return object_field


def main() -> None:
    players_json = read_file("players.json")
    for player_nickname, player_data in players_json.items():
        player_dict = {
            "nickname": player_nickname,
            "email": player_data["email"],
            "bio": player_data["bio"]
        }

        player_dict["guild"] = get_or_create_guild_or_race(
            player_data, "guild", Guild
        )
        




if __name__ == "__main__":
    main()
