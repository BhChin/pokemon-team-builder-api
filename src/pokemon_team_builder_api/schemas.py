from pydantic import BaseModel

class PokemonResponse(BaseModel):
    name: str
    id: int
    types: list[str]
    height: float
    weight: float
    base_stats: dict[str, int]

class TeamResponse(BaseModel):
    team_id: int
    name: str
    pokemon: list[PokemonResponse]
