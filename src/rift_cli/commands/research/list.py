import click

from rift_cli.data.game.gamedata import GameData, game_ctx
from rift_cli.data.reserach.reserach_registry import registry_research
from rift_cli.display.console import console
from rift_cli.functions.research.research_utils import is_available
from rift_cli.utils.colors import color


@click.command
@game_ctx
def list(game: GameData) -> None:
    unlocked: list[str] = [key for key in registry_research if key in game.research]
    available: list[str] = [key for key in registry_research if is_available(game, key)]

    console.log(f"Unlocked {len(unlocked)} of {len(registry_research)} total research nodes")

    if unlocked:
        console.log(f"[{color.green}]Unlocked[/{color.green}]")
        for key in unlocked:
            console.log(f"  [{color.green}]{key}[/{color.green}] (lv. {game.research[key].level})")

    if available:
        console.log(f"[{color.blue}]Available[/{color.blue}]")
        for key in available:
            console.log(f"  [{color.blue}]{key}[/{color.blue}]")

    if not unlocked and not available:
        console.log("No research unlocked or available")
