from fastapi import FastAPI, HTTPException
from contextlib import asynccontextmanager
from pokemon_team_builder_api.pokeapi import get_stats, search_by_name, PokeAPIUnavailableError
from pokemon_team_builder_api.database import get_teams, load_team, initialize_database, get_team_name
from pokemon_team_builder_api.schemas import PokemonResponse, TeamResponse

@asynccontextmanager
async def lifespan(app: FastAPI):
    """lifespan context manager for the FastAPI application."""
    initialize_database()
    yield

app = FastAPI(lifespan=lifespan)

@app.get("/pokemon/{name}", response_model=PokemonResponse)
def read_pokemon(name: str):
    """Fetches a Pokémon's information by its name. If the Pokémon does not exist, returns a 404 error."""
    try:
        data = search_by_name(name)

    except PokeAPIUnavailableError:
        raise HTTPException(status_code=503, detail="Data unavailable. Please try again later.")


    if data is None:
        raise HTTPException(status_code=404, detail="Pokemon not found.")

    return get_stats(data)

@app.get("/teams")
def read_teams() -> dict:
    """Fetches a list of all the team names currently saved in the database."""
    teams = get_teams()
    return {"teams": teams}

@app.get("/teams/{team_id}", response_model=TeamResponse)
def read_team(team_id: int):
    """Fetches a specific team by its ID. If the team does not exist, returns a 404 error."""
    team_name = get_team_name(team_id)
    team = load_team(team_id)

    if team_name is None:
        raise HTTPException(status_code=404, detail="Team not found.")

    return {"team_id": team_id, "name": team_name, "pokemon": team.team}

