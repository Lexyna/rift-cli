

import click

from rift_cli.data.game.gamedata import GameData, game_ctx
from rift_cli.data.reserach.reserach_registry import registry_research
from rift_cli.display.console import console

@click.command
@game_ctx
def list(game: GameData) -> None:

    console.log(f"Total of {len(registry_research)} research objects")

    # list all for now
    for item in registry_research:
        console.log(f"{item}")
        
        for need in registry_research[item].needs:
            console.log(f" - {need} ")
            pass
        pass

    pass