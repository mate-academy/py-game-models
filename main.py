import json
import init_django_orm  # noqa: F401

from db.models import Race, Skill, Player, Guild


def main() -> None:
    with open("players.json", "r") as file:
        players = json.load(file)

        for player, value in players.items():
            race = Race.objects.get_or_create(
                name=value["race"]["name"],
                description=value["race"]["description"],
            )[0]

            if value["race"]["skills"]:
                for skill in value["race"]["skills"]:

                    Skill.objects.get_or_create(
                        name=skill["name"],
                        bonus=skill["bonus"],
                        race=race,
                    )

            guild = None
            if value["guild"]:
                guild = Guild.objects.get_or_create(
                    name=value["guild"]["name"],
                    description=value["guild"]["description"],
                )[0]

            Player.objects.get_or_create(
                nickname=player,
                email=value["email"],
                bio=value["bio"],
                race=race,
                guild=guild,
            )


if __name__ == "__main__":
    main()
