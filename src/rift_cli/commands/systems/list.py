
from rich.table import Table

from rift_cli.data.game.gamedata import GameData, game_ctx
import click

from rift_cli.display.console import console
from rift_cli.utils.colors import color

@click.command
@game_ctx
def list(game: GameData) -> None:
    system_table = Table(title="systems")
    system_table.box = None

    system_table.add_column("name")
    system_table.add_column("id")
    system_table.add_column("planets")
    system_table.add_column("neighbors")
    system_table.add_column("planet names")

    for s in game.systems.values():

        planet_names: str = ""
        for planet_id in s.planets:
            if planet_id in game.planets:
                planet_names += f"[{color.yellow}]" + game.planets[planet_id].name + f"[/{color.yellow}] "

        system_table.add_row(f"[{color.yellow}]{s.name}",
                            f"[{color.cyan}]{s.id}",
                            f"{len(s.planets)}",
                            f"{len(s.neighbors)}",
                            planet_names)

    console.log(system_table)
    pass
