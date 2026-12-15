import init_django_orm  # noqa: F401
import json

from db.models import Race, Skill, Player, Guild


def read_file(file_name: str) -> Dict:
    with open(file_name, "r", encoding="utf-8") as file:
        data = json.load(file)
    return data


def main() -> None:
    players_json = read_file("players.json")
    for player_nickname, player_data in players_json.items():
        player_dict = {
            "nickname": player_nickname,
            "email": player_data["email"],
            "bio": player_data["bio"]
        }

        guild = None
        if player_data["guild"] is not None:
            guild = Guild.objects.get_or_create(name=player_data["guild"]["name"])[0]
            description = player_data["guild"]["description"]
            if description is not None:
                guild.description = description
                guild.save()
        player_dict["guild"] = guild




if __name__ == "__main__":
    main()
