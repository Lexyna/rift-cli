from rift_cli.data.game.gamedata import GameData
from rift_cli.data.reserach.research import Reserach
from rift_cli.data.reserach.reserach_registry import registry_research


def is_unlocked(game: GameData, key: str) -> bool:
    return key in game.research


def requirements_met(game: GameData, research: Reserach) -> bool:
    return all(
        need_key in game.research and game.research[need_key].level >= need_lv
        for need_key, need_lv in research.needs
    )


def is_available(game: GameData, key: str) -> bool:
    return key not in game.research and requirements_met(game, registry_research[key])
