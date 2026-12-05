from rift_cli.data.reserach.research import Reserach
from rift_cli.utils.vars import RESEARCH_ID


registry_research: dict[str, Reserach] = {
    RESEARCH_ID.TEST1: Reserach(level=1),
    RESEARCH_ID.TEST2: Reserach(level=1),

    RESEARCH_ID.TEST3: Reserach(level=1, needs=[(RESEARCH_ID.TEST1, 5), (RESEARCH_ID.TEST2, 2)]),
    RESEARCH_ID.TEST4: Reserach(level=1, needs=[(RESEARCH_ID.TEST1, 2)]),
    RESEARCH_ID.TEST5: Reserach(level=1, needs=[(RESEARCH_ID.TEST2, 3)]),

    RESEARCH_ID.TEST6: Reserach(level=1, needs=[(RESEARCH_ID.TEST3, 1), (RESEARCH_ID.TEST4, 2)]),
    RESEARCH_ID.TEST7: Reserach(level=1, needs=[(RESEARCH_ID.TEST5, 2)]),

    RESEARCH_ID.TEST8: Reserach(level=1, needs=[(RESEARCH_ID.TEST6, 1), (RESEARCH_ID.TEST7, 1)]),
}
