import init_django_orm  # noqa: F401
import json
from db.models import Race, Skill, Player, Guild


def main() -> None:
    with open("players.json", "r") as config:
        players = json.load(config)

    for nickname, player_info in players.items():

        race = player_info["race"]
        player_race, created_race = Race.objects.get_or_create(
            name=race["name"],
            defaults={"description": race["description"]}
        )

        if created_race:
            skills = race["skills"]
            for skill in skills:
                Skill.objects.create(
                    name=skill["name"],
                    bonus=skill["bonus"],
                    race=player_race
                )

        if player_info.get("guild"):
            guild = player_info["guild"]
            player_guild, _ = Guild.objects.get_or_create(
                name=guild["name"],
                defaults={"description": guild["description"]}
            )
        else:
            player_guild = None

        Player.objects.create(
            nickname=nickname,
            email=player_info["email"],
            bio=player_info["bio"],
            race=player_race,
            guild=player_guild
        )


if __name__ == "__main__":
    main()
