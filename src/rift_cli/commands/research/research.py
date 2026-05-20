from rift_cli.commands.research.list import list
from rift_cli.commands.research.tree import tree

import click

@click.group
def research() -> None:
    pass

research.add_command(list)
research.add_command(tree)