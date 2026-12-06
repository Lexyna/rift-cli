import random

from rift_cli.data.game.gamedata import GameData
from rift_cli.data.planetdata import PlanetData
from rift_cli.data.systemdata import SystemData
from rift_cli.functions.generic.generators import generate_id, generate_system_name
from rift_cli.functions.planets.planet import create_planet, generate_planet_position

MIN_DISTANCE_LY = 0.5
MAX_DISTANCE_LY = 25.0

def create_system(starting: bool = False) -> tuple[SystemData, list[PlanetData]]:
    system = SystemData(generate_id(), generate_system_name())

    planets: list[PlanetData] = []
    prev_position = 0.0
    for i in range(random.randint(1, 8)):
        planet = create_planet(starting=starting and i == 0)
        # planets are points on a line, 0 is the star; list order is neighbor order
        planet.position = generate_planet_position(prev_position)
        prev_position = planet.position
        system.planets.append(planet.id)
        planets.append(planet)

    return system, planets

def generate_distance() -> float:
    return round(random.uniform(MIN_DISTANCE_LY, MAX_DISTANCE_LY), 2)

def connect_systems(a: SystemData, b: SystemData, distance: float | None = None) -> float:
    d = generate_distance() if distance is None else distance
    a.neighbors[b.id] = d
    b.neighbors[a.id] = d
    return d

def create_system_graph(count: int) -> tuple[list[SystemData], list[PlanetData]]:
    systems: list[SystemData] = []
    planets: list[PlanetData] = []

    for i in range(count):
        system, system_planets = create_system(starting=(i == 0))
        systems.append(system)
        planets.extend(system_planets)

    if count <= 1:
        return systems, planets

    rest = systems[1:]
    random.shuffle(rest)
    connected: list[SystemData] = [systems[0]]
    for system in rest:
        connect_systems(random.choice(connected), system)
        connected.append(system)

    for _ in range(max(1, count // 5)):
        a, b = random.sample(systems, 2)
        if a is not b and b.id not in a.neighbors:
            connect_systems(a, b)

    return systems, planets

def find_edge_system(game: GameData) -> SystemData | None:
    if not game.systems:
        return None
    return min(game.systems.values(), key=lambda s: len(s.neighbors))

def discover_system(game: GameData, attach_to_id: str | None = None,
                    starting: bool = False) -> tuple[SystemData, list[PlanetData]] | None:
    if attach_to_id is not None:
        attach_to = game.systems.get(attach_to_id)
    else:
        attach_to = find_edge_system(game)

    system, planets = create_system(starting=starting)
    if attach_to is not None:
        connect_systems(attach_to, system)

    game.systems[system.id] = system
    for planet in planets:
        game.planets[planet.id] = planet

    return system, planets
