import click

from rift_cli.data.buildings.building import Building
from rift_cli.data.buildings.resources.mine import Mine
from rift_cli.data.cost.cost import Cost
from rift_cli.data.cost.cost_loader import building_costs
from rift_cli.data.game.gamedata import GameData, game_ctx
from rift_cli.data.planetdata import PlanetData
from rift_cli.data.resources import ResourceType, resource_to_key
from rift_cli.display.console import console
from rift_cli.display.formatter import format_number, number_to_roman
from rift_cli.functions.generic.cost_utils import (
    Payment,
    can_pay_exact,
    exact_payments,
    get_missing_exact,
    pay_resources,
    valid_stacks_for,
)
from rift_cli.utils.vars import BUILDING_ID
from rift_cli.data.buildings.building_registry import registry_building_create

@click.command
@game_ctx
@click.argument("name")
@click.argument("planet_id")
def build(game: GameData, name: str, planet_id: str) -> None:

    building: Building | None = None

    match name:
        case BUILDING_ID.METALMINE: building = Mine(extract=ResourceType.METAL)
        case BUILDING_ID.MINERALMINE: building = Mine(extract=ResourceType.MINERAL)
        case BUILDING_ID.CRYSTALMINE: building = Mine(extract=ResourceType.CRYSTAL)
        case BUILDING_ID.GASSIPHON: building = Mine(extract=ResourceType.GAS)
        case BUILDING_ID.HARVESTER: building = Mine(extract=ResourceType.ORGANIC)
        case BUILDING_ID.COLLECTOR: building = Mine(extract=ResourceType.LIQUID)
        case _: building = None

    if building is None:
        console.log(f"No building '{name}' found", f"bold")
        return

    if not name in building_costs:
        console.log(f"No cost defined for building '{name}' in the cost sheet")
        return

    create_new_building(game, building, planet_id, building_costs[name])
    pass

def create_new_building(game: GameData, building: Building, planet_id: str, cost: Cost) -> None:

    if not planet_id in game.planets:
        console.log(f"No planets with id '{planet_id}' found")
        return

    planet: PlanetData = game.planets[planet_id]

    if len(planet.slots) >= planet.max_slots:
        console.log("No available slot on this planet")
        return

    payments = select_payments(game, cost)

    if payments is None:
        console.log(f"Build aborted, no resources spent")
        return

    # pay for the building before adding it
    pay_resources(game, payments)

    # add building
    game.planets[planet_id].slots.append(building.id)
    building.planet_id = planet_id
    game.buildings[building.id] = building

    if building.name in registry_building_create:
        registry_building_create[building.name](building, game)

    console.log(f"Added new building '{building.name}({building.id})' on planet '{game.planets[planet_id].name}'")
    pass

def select_payments(game: GameData, cost: Cost) -> list[Payment] | None:
    console.print("[bold]Build cost:[/bold]")
    for res_type, entry in cost.ordered():
        console.print(f"  {entry.format(res_type)}")

    missing = get_missing_exact(game, cost)

    while True:
        if missing:
            missing_msg = ", ".join(f"{amount} {entry.min_grade.name} {res_type.name}"
                                    for res_type, entry, _, amount in missing)
            console.print(f"[dim]1) Default - pay exact resources (missing: {missing_msg})[/dim]")
        else:
            console.print("1) Default - pay exact resources")
        console.print("2) Choose resources")
        console.print("0) Cancel")

        choice = click.prompt("Select payment option", type=click.IntRange(0, 2))

        if choice == 0:
            return None

        if choice == 1:
            if not can_pay_exact(game, cost):
                console.print("[dim]Not enough exact resources for this option[/dim]")
                continue
            return exact_payments(game, cost)

        if choice == 2:
            return select_payments_manual(game, cost)

def select_payments_manual(game: GameData, cost: Cost) -> list[Payment] | None:
    remaining: dict[str, int] = {key: res.amount for key, res in game.resources.items()}
    payments: list[Payment] = []

    for res_type, entry in cost.ordered():

        stacks = valid_stacks_for(game, res_type, entry, remaining)

        if not stacks:
            console.print(f"No valid {res_type.format()} resources "
                          f"(need {entry.amount} with grade >= {entry.min_grade.name}, lv >= {entry.min_lv})")
            return None

        console.print(f"Select {res_type.format()} for [bold]{entry.amount}[/bold] "
                      f"(grade >= {entry.min_grade.name}, lv >= {entry.min_lv}):")

        for i, res in enumerate(stacks, 1):
            key = resource_to_key(res)
            console.print(f"  {i}) {res.grade.format()} {res.type.format()}({number_to_roman(res.lv)})"
                          f" - {format_number(remaining[key])} available")

        selection = click.prompt("Select resource", type=click.IntRange(1, len(stacks)))
        chosen = stacks[selection - 1]
        key = resource_to_key(chosen)

        remaining[key] -= entry.amount
        payments.append((key, entry.amount))

    return payments
