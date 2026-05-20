
from rich.columns import Columns
from rich.tree import Tree
from rift_cli.display.console import console
from rift_cli.data.game.gamedata import GameData, game_ctx
from rift_cli.data.reserach.reserach_registry import registry_research

import click

from rift_cli.utils.colors import color

@click.command
@game_ctx
def tree(game: GameData) -> None:
    
    tree_list: list[Tree] = []

    for key in registry_research:
        if key in game.research:
            continue

        res = registry_research[key]
        research_tree: Tree = Tree(key)
        
        show: bool = False

        for need in res.needs:

            need_key = need[0]
            need_lv = need[1]

            col = color.red
            lv_has: int = 0


            if need_key in game.research:
                show = True
                col = color.orange
                lv_has = game.research[need_key].level

                if lv_has >= need_lv:
                    col = color.green

            research_tree.add(f"[{col}]{need_key} ({lv_has}/{need_lv})")
            pass

        if show or len(registry_research[key].needs) == 0:
            tree_list.append(research_tree)
        pass

    coloumns = Columns(tree_list)
    console.log(coloumns)

    pass