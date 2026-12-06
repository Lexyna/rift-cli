from dataclasses import dataclass, field

@dataclass
class SystemData:
    id: str
    name: str
    planets: list[str] = field(default_factory=list)
    neighbors: dict[str, float] = field(default_factory=dict)
