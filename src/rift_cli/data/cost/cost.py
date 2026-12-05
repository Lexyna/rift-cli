from dataclasses import dataclass, field

from rift_cli.data.resources import Grade, ResourceType
from rift_cli.display.formatter import number_to_roman

COST_ORDER: list[ResourceType] = [
    ResourceType.METAL,
    ResourceType.MINERAL,
    ResourceType.CRYSTAL,
    ResourceType.LIQUID,
    ResourceType.ORGANIC,
    ResourceType.GAS,
]

@dataclass
class CostEntry:
    amount: int = 0
    min_grade: Grade = Grade.IMPURE
    min_lv: int = 1

    @classmethod
    def parse(cls, cell: str) -> "CostEntry | None":
        # GRADE:AMOUNT:LV
        cell = cell.strip()
        if not cell:
            return None

        parts = cell.split(":")
        if len(parts) != 3:
            raise ValueError(f"Invalid cost cell '{cell}', expected GRADE:AMOUNT:LV")

        grade_name = parts[0].strip().upper()
        if grade_name not in Grade.__members__:
            raise ValueError(f"Unknown grade '{parts[0]}' in cost cell '{cell}'")

        return cls(amount=int(parts[1]), min_grade=Grade[grade_name], min_lv=int(parts[2]))

    def format(self, res_type: ResourceType) -> str:
        return (f"{self.amount} {self.min_grade.format()} {res_type.format()}"
                f" (lv >= {number_to_roman(self.min_lv)})")

@dataclass
class Cost:
    entries: dict[ResourceType, CostEntry] = field(default_factory=dict)

    def ordered(self) -> list[tuple[ResourceType, CostEntry]]:
        return [(res_type, self.entries[res_type]) for res_type in COST_ORDER if res_type in self.entries]
