from rich.tree import Tree
from rich.columns import Columns

from rift_cli.data.game.gamedata import GameData, game_ctx
import click

from rift_cli.data.resources import Grade, Resource, print_resource
from rift_cli.display.console import console

@click.command
@game_ctx
def tree(game: GameData) -> None:
    
    tree_list: list[Tree] = []

    grouped_planet_ids: set[str] = set()

    for s in game.systems.values():
        system_tree = Tree(f"[magenta]{s.name}[/magenta] ({len(s.planets)} planets)")

        for planet_id in s.planets:
            grouped_planet_ids.add(planet_id)
            if planet_id not in game.planets:
                continue
            p = game.planets[planet_id]

            planet_tree = system_tree.add(p.name + f" ({len(p.slots)}/{p.max_slots})")

            building_branch = planet_tree.add("buildings")
            for id in p.slots:
                if id in game.buildings:
                    building_branch.add(game.buildings[id].get_name() + f" (lv.{game.buildings[id].level})")

            resource_brnach = planet_tree.add("Resources")
            for value in p.deposits:
                res = value.resource
                resource_brnach.add(print_resource(res) + f" [dim](depth {value.depth}, diff {value.extraction_diff})[/dim]")

        tree_list.append(system_tree)

    for p in game.planets.values():
        if p.id in grouped_planet_ids:
            continue

        planet_tree = Tree(p.name + f" ({len(p.slots)}/{p.max_slots})")

        building_branch = planet_tree.add("buildings")
        for id in p.slots:
            if id in game.buildings:
                building_branch.add(game.buildings[id].get_name() + f" (lv.{game.buildings[id].level})")

        resource_brnach = planet_tree.add("Resources")
        for value in p.deposits:
            res = value.resource
            resource_brnach.add(print_resource(res))

        tree_list.append(planet_tree)

    
    coloumns = Columns(tree_list)
    console.log(coloumns)

    pass
