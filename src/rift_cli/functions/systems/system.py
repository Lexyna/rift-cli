import random

from rift_cli.data.planetdata import PlanetData
from rift_cli.data.systemdata import SystemData
from rift_cli.functions.generic.generators import generate_id, generate_system_name
from rift_cli.functions.planets.planet import create_planet

def create_system() -> tuple[SystemData, list[PlanetData]]:
    system = SystemData(generate_id(), generate_system_name())

    planets: list[PlanetData] = []
    for _ in range(random.randint(1, 8)):
        planet = create_planet()
        system.planets.append(planet.id)
        planets.append(planet)

    return system, planets
