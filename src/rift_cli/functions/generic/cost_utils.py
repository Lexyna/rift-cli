from rift_cli.data.cost.cost import Cost, CostEntry
from rift_cli.data.game.gamedata import GameData
from rift_cli.data.resources import Resource, ResourceType, resource_to_key

Payment = tuple[str, int]

def entry_key(res_type: ResourceType, entry: CostEntry) -> str:
    return resource_to_key(Resource(grade=entry.min_grade, type=res_type, lv=entry.min_lv))

def get_missing_exact(game: GameData, cost: Cost) -> list[tuple[ResourceType, CostEntry, int, int]]:
    missing: list[tuple[ResourceType, CostEntry, int, int]] = []

    for res_type, entry in cost.ordered():
        key = entry_key(res_type, entry)
        held: int = game.resources[key].amount if key in game.resources else 0
        if held < entry.amount:
            missing.append((res_type, entry, held, entry.amount - held))

    return missing

def can_pay_exact(game: GameData, cost: Cost) -> bool:
    return not get_missing_exact(game, cost)

def exact_payments(game: GameData, cost: Cost) -> list[Payment]:
    return [(entry_key(res_type, entry), entry.amount) for res_type, entry in cost.ordered()]

def valid_stacks_for(game: GameData, res_type: ResourceType, entry: CostEntry,
                     remaining: dict[str, int]) -> list[Resource]:
    stacks: list[Resource] = []

    for key, res in game.resources.items():
        if res.type != res_type:
            continue
        if res.grade.grade < entry.min_grade.grade:
            continue
        if res.lv < entry.min_lv:
            continue
        if remaining.get(key, res.amount) < entry.amount:
            continue
        stacks.append(res)

    stacks.sort(key=lambda r: (r.grade.grade, r.lv))
    return stacks

def pay_resources(game: GameData, payments: list[Payment]) -> None:
    for key, amount in payments:
        if key in game.resources:
            game.resources[key].amount -= amount
    pass
