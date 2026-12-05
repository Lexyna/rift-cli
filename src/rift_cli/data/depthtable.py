import random

from rift_cli.data.resources import Grade

DEPTH_MIN: int = 1
DEPTH_MAX: int = 5

DEPTH_DISTRIBUTION: list[int] = [20, 20, 20, 20, 20]

EXTRACTION_DIFF_TABLE: dict[int, tuple[int, int]] = {
    1: (1, 3),
    2: (4, 7),
    3: (8, 12),
    4: (13, 18),
    5: (19, 25),
}

RES_LV_TABLE: dict[int, tuple[int, int]] = {
    1: (1, 4),
    2: (5, 9),
    3: (10, 15),
    4: (16, 22),
    5: (23, 30),
}

GRADE_TABLE: dict[int, list[tuple[Grade, int]]] = {
    1: [(Grade.IMPURE, 100)],
    2: [(Grade.IMPURE, 60), (Grade.CRUDE, 30), (Grade.COMMON, 10)],
    3: [(Grade.IMPURE, 20), (Grade.CRUDE, 45), (Grade.COMMON, 25), (Grade.REFINED, 10)],
    4: [(Grade.CRUDE, 20), (Grade.COMMON, 45), (Grade.REFINED, 25), (Grade.PURE, 10)],
    5: [(Grade.COMMON, 20), (Grade.REFINED, 45), (Grade.PURE, 25), (Grade.PRISTINE, 10)],
}

def roll_depth() -> int:
    return random.choices(range(DEPTH_MIN, DEPTH_MAX + 1), weights=DEPTH_DISTRIBUTION)[0]

def roll_extraction_diff(depth: int) -> int:
    diff_min, diff_max = EXTRACTION_DIFF_TABLE[depth]
    return random.randint(diff_min, diff_max)

def roll_res_lv(depth: int) -> int:
    lv_min, lv_max = RES_LV_TABLE[depth]
    return random.randint(lv_min, lv_max)

def roll_grade(depth: int) -> Grade:
    grades = [grade for grade, _ in GRADE_TABLE[depth]]
    weights = [percent for _, percent in GRADE_TABLE[depth]]
    return random.choices(grades, weights=weights)[0]
