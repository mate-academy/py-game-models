import init_django_orm  # noqa: F401
import json

from db.models import Race, Skill, Player, Guild


def main() -> None:
    with open("players.json") as file:
        players = json.load(file)

    for nickname, info in players.items():
        email = info.get("email")
        bio = info.get("bio")

        race_record = None
        race_dict = info.get("race")
        if race_dict:
            race_name = race_dict.get("name")
            race_description = race_dict.get("description")
            if race_name:
                race_record = Race.objects.filter(name=race_name).first()
                if race_record is None:
                    race_record = Race.objects.create(
                        name=race_name,
                        description=race_description
                    )

            race_dict_skills = race_dict.get("skills")
            if race_dict_skills:
                for race_dict_skill in race_dict_skills:
                    skill_name = race_dict_skill.get("name")
                    skill_bonus = race_dict_skill.get("bonus")
                    if skill_name:
                        skill_record = Skill.objects.filter(
                            name=skill_name
                        ).first()
                        if skill_record is None:
                            skill_record = Skill.objects.create(
                                name=skill_name,
                                bonus=skill_bonus,
                                race=race_record
                            )

        guild_record = None
        guild_dict = info.get("guild")
        if guild_dict:
            guild_name = guild_dict.get("name")
            if guild_name:
                guild_record = Guild.objects.filter(name=guild_name).first()
                if guild_record is None:
                    guild_record = Guild.objects.create(
                        name=guild_name,
                        description=guild_dict.get("description"),
                    )

        Player.objects.create(
            nickname=nickname,
            email=email,
            bio=bio,
            race=race_record,
            guild=guild_record,
        )


if __name__ == "__main__":
    main()
