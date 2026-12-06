
from rich.table import Table
from rich.tree import Tree

from rift_cli.data.game.gamedata import GameData, game_ctx
import click

from rift_cli.data.resources import print_resource
from rift_cli.data.systemdata import SystemData
from rift_cli.data.planetdata import PlanetData
from rift_cli.display.console import console
from rift_cli.utils.colors import color
from rift_cli.functions.planets.planet import planet_distance

@click.command
@game_ctx
@click.option("--table", "-t", is_flag=True, default=False,
              help="Displays the system as a table instead of a tree")
@click.argument("system_id")
def show(game: GameData, system_id: str, table: bool) -> None:

    if not system_id in game.systems:
        console.log(f"No system with id '{system_id}' found")
        return

    system = game.systems[system_id]

    if table:
        show_table(game, system_id)
    else:
        show_tree(game, system_id)

    show_neighbors(game, system)
    pass

def show_neighbors(game: GameData, system: SystemData) -> None:

    neighbor_table = Table(title=f"neighbors of [{color.yellow}]{system.name}[/{color.yellow}]")
    neighbor_table.box = None

    neighbor_table.add_column("name")
    neighbor_table.add_column("id")
    neighbor_table.add_column("distance")

    for neighbor_id, distance in sorted(system.neighbors.items(), key=lambda kv: kv[1]):
        if not neighbor_id in game.systems:
            continue
        n = game.systems[neighbor_id]

        neighbor_table.add_row(f"[{color.yellow}]{n.name}",
                               f"[{color.cyan}]{n.id}",
                               f"{distance:.2f} ly")

    if not system.neighbors:
        neighbor_table.add_row("[dim]none", "[dim]-", "[dim]-")

    console.log(neighbor_table)
    pass

def show_tree(game: GameData, system_id: str) -> None:

    system = game.systems[system_id]

    system_tree = Tree(f"[{color.magenta}]{system.name}[/{color.magenta}] ({len(system.planets)} planets)")

    prev: PlanetData | None = None
    for planet_id in system.planets:
        if not planet_id in game.planets:
            continue
        p = game.planets[planet_id]

        position_info = f"{p.position:.2f} ls from star"
        if prev is not None:
            position_info += f", {planet_distance(prev, p):.2f} ls from {prev.name}"

        planet_tree = system_tree.add(f"[{color.yellow}]{p.name}[/{color.yellow}] ({len(p.slots)}/{p.max_slots}) [dim]({position_info})[/dim]")
        prev = p

        building_branch = planet_tree.add("buildings")
        for id in p.slots:
            if id in game.buildings:
                building_branch.add(game.buildings[id].get_name() + f" (lv.{game.buildings[id].level})")

        resource_branch = planet_tree.add("Resources")
        for value in p.deposits:
            res = value.resource
            resource_branch.add(print_resource(res) + f" [dim](depth {value.depth}, diff {value.extraction_diff})[/dim]")

    console.log(system_tree)
    pass

def show_table(game: GameData, system_id: str) -> None:

    system = game.systems[system_id]

    planet_table = Table(title=f"[{color.yellow}]{system.name}[/{color.yellow}] ({len(system.planets)} planets)")
    planet_table.box = None

    planet_table.add_column("name")
    planet_table.add_column("id")
    planet_table.add_column("slots")
    planet_table.add_column("position")
    planet_table.add_column("distance")
    planet_table.add_column("deposits")

    prev: PlanetData | None = None
    for planet_id in system.planets:
        if not planet_id in game.planets:
            continue
        p = game.planets[planet_id]

        resources: str = ""
        for res in p.deposits:
            resources += f"[{res.resource.type.col}]" + res.resource.type.name + f"(d{res.depth})" + f"[/{res.resource.type.col}] "

        planet_table.add_row(f"[{color.yellow}]{p.name}",
                            f"[{color.cyan}]{p.id}",
                            f"{len(p.slots)}/{p.max_slots}",
                            f"{p.position:.2f} ls",
                            "-" if prev is None else f"{planet_distance(prev, p):.2f} ls",
                            resources)
        prev = p

    console.log(planet_table)
    pass
