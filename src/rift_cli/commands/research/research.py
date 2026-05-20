from rift_cli.commands.research.list import list

import click

@click.group
def research() -> None:
    pass

research.add_command(list)