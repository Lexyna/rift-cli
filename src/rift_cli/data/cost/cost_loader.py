import csv
import os

from rift_cli.data.cost.cost import Cost, CostEntry
from rift_cli.data.resources import ResourceType

# BUILDING_ID;METAL;MINERAL;CRYSTAL;LIQUID;ORGANIC;GAS
# "GRADE:AMOUNT:LV",  "CRUDE:1000:1"
COST_SHEET_PATH: str = os.path.join(os.path.dirname(__file__), "building_costs.csv")

def load_building_costs(path: str = COST_SHEET_PATH) -> dict[str, Cost]:

    costs: dict[str, Cost] = {}

    with open(path, newline="") as f:
        reader = csv.reader(f, delimiter=";")
        header = [h.strip().upper() for h in next(reader)]

        for row in reader:
            if not row or not row[0].strip():
                continue

            building_id: str = row[0].strip()
            entries: dict[ResourceType, CostEntry] = {}

            for col in range(1, min(len(header), len(row))):
                res_name = header[col]
                if res_name not in ResourceType.__members__:
                    raise ValueError(f"Unknown resource column '{res_name}' in cost sheet '{path}'")

                entry = CostEntry.parse(row[col])
                if entry is not None:
                    entries[ResourceType[res_name]] = entry

            costs[building_id] = Cost(entries=entries)

    return costs

building_costs: dict[str, Cost] = load_building_costs()
