

import click

from rift_cli.data.game.gamedata import GameData, game_ctx
from rift_cli.data.reserach.reserach_registry import registry_research
from rift_cli.display.console import console

@click.command
@game_ctx
def list(game: GameData) -> None:

    console.log(f"Unlocked {len(game.research)} of {len(registry_research)} total research nodes")

    for item in game.research:
        console.log(f"{item}")
    pass