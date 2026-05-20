
from attr import dataclass

@dataclass
class Reserach:
    level: int = 1
    needs: list[(str, int)] = []