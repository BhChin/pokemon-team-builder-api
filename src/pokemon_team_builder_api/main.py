from fastapi import FastAPI, HTTPException
from pokemon_team_builder_api.pokeapi import get_stats, search_by_name

app = FastAPI()

@app.get("/pokemon/{name}")
async def read_pokemon(name: str):
    data = search_by_name(name)

    if data is None:
        raise HTTPException(status_code=404, detail="Pokemon not found")
    return get_stats(data)

