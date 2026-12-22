from fastapi import FastAPI, HTTPException
from contextlib import asynccontextmanager
from pokemon_team_builder_api.pokeapi import get_stats, search_by_name, PokeAPIUnavailableError
from pokemon_team_builder_api.database import get_teams, load_team, initialize_database


@asynccontextmanager
async def lifespan(app: FastAPI):
    """lifespan context manager for the FastAPI application."""
    initialize_database()
    yield

app = FastAPI(lifespan=lifespan)

@app.get("/pokemon/{name}")
def read_pokemon(name: str) -> dict:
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

@app.get("/teams/{team_id}")
def read_team(team_id: int):
    """Fetches a specific team by its ID. If the team does not exist, returns a 404 error."""
    team = load_team(team_id)

    if team is None:
        raise HTTPException(status_code=404, detail="Team not found.")

    return team

