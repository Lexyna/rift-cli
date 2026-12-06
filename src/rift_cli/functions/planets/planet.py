import random

from rift_cli.data.depthtable import roll_depth, roll_extraction_diff, roll_grade, roll_res_lv
from rift_cli.data.resources import Deposit, Resource, ResourceType
from rift_cli.functions.generic.generators import generate_id, generate_planet_name
from rift_cli.data.planetdata import PlanetData

BASE_AMOUNTS: dict[ResourceType, int] = {
    ResourceType.METAL: 4000,
    ResourceType.MINERAL: 3000,
    ResourceType.CRYSTAL: 2000,
    ResourceType.LIQUID: 2500,
    ResourceType.ORGANIC: 2500,
    ResourceType.GAS: 2000,
}

MIN_PLANET_DISTANCE_LS = 20.0
MAX_PLANET_DISTANCE_LS = 300.0

def generate_planet_position(prev_position: float) -> float:
    return round(prev_position + random.uniform(MIN_PLANET_DISTANCE_LS, MAX_PLANET_DISTANCE_LS), 2)

def planet_distance(a: PlanetData, b: PlanetData) -> float:
    """Distance between two planets in lightseconds."""
    return round(abs(a.position - b.position), 2)

def create_deposit(res_type: ResourceType | None = None,
                   depth: int | None = None,
                   extraction_diff: int | None = None) -> Deposit:

    if res_type is None:
        res_type = random.choice(list(ResourceType))

    if depth is None:
        depth = roll_depth()

    if extraction_diff is None:
        extraction_diff = roll_extraction_diff(depth)

    amount: int = BASE_AMOUNTS[res_type] * depth * extraction_diff

    resource = Resource(grade=roll_grade(depth),
                        type=res_type,
                        amount=amount,
                        lv=roll_res_lv(depth))

    return Deposit(resource=resource, extraction_diff=extraction_diff, depth=depth)

def create_planet(starting: bool = False) -> PlanetData:
    data = PlanetData(generate_id(), generate_planet_name(), 3)

    if starting:
        data.deposits.append(create_deposit(ResourceType.METAL, depth=1, extraction_diff=1))
        data.deposits.append(create_deposit(ResourceType.CRYSTAL, depth=1, extraction_diff=1))
        remaining: int = random.randint(1, 6)
    else:
        remaining: int = random.randint(3, 8)

    for _ in range(remaining):
        data.deposits.append(create_deposit())

    return data
