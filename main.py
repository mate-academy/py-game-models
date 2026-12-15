import json

import init_django_orm  # noqa: F401

from db.models import Race, Skill, Player, Guild


def main() -> None:
    with open("players.json", "r") as f:
        players = json.load(f)
    for player, player_data in players.items():
        guild_dict = player_data.get("guild")
        guild = None
        if guild_dict:
            guild_name = guild_dict["name"]
            description = guild_dict.get("description")
            guild, created = Guild.objects.get_or_create(
                name=guild_name,
                defaults={
                    "name": guild_name,
                    "description": description})
        nickname = player
        email = player_data["email"]
        bio = player_data["bio"]
        name_race = player_data["race"]["name"]
        description = player_data["race"]["description"]
        race, created = Race.objects.get_or_create(
            name=name_race,
            defaults={
                "name": name_race,
                "description": description})
        skills = player_data["race"]["skills"]
        for skill in skills:
            skill_name = skill["name"]
            bonus = skill["bonus"]
            _, _ = Skill.objects.get_or_create(
                name=skill_name,
                bonus=bonus,
                race=race,
                defaults={
                    "name": skill_name,
                    "bonus": bonus,
                    "race": race})
        player_db = Player(nickname=nickname,
                           email=email,
                           bio=bio,
                           race=race,
                           guild=guild)
        player_db.save()


if __name__ == "__main__":
    main()
