from rich.columns import Columns
from rich.tree import Tree

import click

from rift_cli.data.game.gamedata import GameData, game_ctx
from rift_cli.data.reserach.reserach_registry import registry_research
from rift_cli.display.console import console
from rift_cli.utils.colors import color


def requirement_status(game: GameData, need_key: str, need_lv: int) -> tuple[str, int]:
    """Return the display colour and current level for a research requirement."""
    if need_key not in game.research:
        return color.red, 0

    level: int = game.research[need_key].level

    if level >= need_lv:
        return color.green, level

    return color.yellow, level


@click.command
@game_ctx
def tree(game: GameData) -> None:
    tree_list: list[Tree] = []

    for key, research in registry_research.items():
        if key in game.research:
            continue

        research_tree: Tree = Tree(f"[{color.red}]{key}[/{color.red}]")

        for need_key, need_lv in research.needs:
            col, level = requirement_status(game, need_key, need_lv)
            research_tree.add(f"[{col}]{need_key} ({level}/{need_lv})[/{col}]")

        tree_list.append(research_tree)

    if not tree_list:
        console.log("All research unlocked")
        return

    console.log(Columns(tree_list))
