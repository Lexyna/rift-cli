
from typing import Callable

from rift_cli.modifiers.res_modifier import Modifier, ResModifier

modify = Callable[[ResModifier], ResModifier]

registry_res_modifier: dict[str, Modifier]