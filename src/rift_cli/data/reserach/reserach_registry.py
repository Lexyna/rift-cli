

from rift_cli.data.reserach.research import Reserach
from rift_cli.utils.vars import RESEARCH_ID


registry_research: dict[str, Reserach] = {
    RESEARCH_ID.TEST1:Reserach(1),
    RESEARCH_ID.TEST2: Reserach(1),
    RESEARCH_ID.TEST3: Reserach(1, [(RESEARCH_ID.TEST1, 5), (RESEARCH_ID.TEST2, 2)]),
}