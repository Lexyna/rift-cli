from pydantic import BaseModel, Field


class Reserach(BaseModel):
    level: int = 1
    needs: list[tuple[str, int]] = Field(default_factory=list)
