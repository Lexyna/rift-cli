from rift_cli.data.game.gamedata import game_ctx, GameData
from rift_cli.commands.systems.list import list
from rift_cli.commands.systems.show import show
import click

@click.group
def systems() -> None:
    pass

systems.add_command(list)
systems.add_command(show)
