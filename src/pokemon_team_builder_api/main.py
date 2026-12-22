from fastapi import FastAPI, HTTPException
from pokemon_team_builder_api.pokeapi import get_stats, search_by_name, PokeAPIUnavailableError
from pokemon_team_builder_api.database import get_teams, load_team


app = FastAPI()

@app.get("/pokemon/{name}")
def read_pokemon(name: str):
    try:
        data = search_by_name(name)

    except PokeAPIUnavailableError:
        raise HTTPException(status_code=503, detail="Data unavailable. Please try again later.")


    if data is None:
        raise HTTPException(status_code=404, detail="Pokemon not found.")

    return get_stats(data)

@app.get("/teams")
def read_teams():
    teams = get_teams()
    return {"teams": teams}

@app.get("/teams/{team_id}")
def read_team(team_id: int):

    team = load_team(team_id)

    if team is None:
        raise HTTPException(status_code=404, detail="Team not found.")

    return team

