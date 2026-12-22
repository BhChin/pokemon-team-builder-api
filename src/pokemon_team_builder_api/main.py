from fastapi import FastAPI, HTTPException
from pokemon_team_builder_api.pokeapi import get_stats, search_by_name, PokeAPIUnavailableError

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



