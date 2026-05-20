from enum import Enum

from rift_cli.data.resources import ResourceType
from rift_cli.utils.colors import color


class ResModifier:
    name: str
    flat: int
    multiplier: int
    allowed_types: list[ResourceType]