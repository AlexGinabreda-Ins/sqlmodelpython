from fastapi import FastAPI
from sqlmodel import Session, select

from models import Team, Player
from database import engine, create_db_and_tables

app = FastAPI()

@app.on_event("startup")
def on_startup():
    create_db_and_tables()

@app.get("/")
def root():
    return {"msg": "API Waterpolo - Equipos y Jugadores"}


@app.get("/teams/")
def read_teams():
    with Session(engine) as session:
        teams = session.exec(select(Team)).all()
        return teams

@app.get("/teams/{team_id}")
def get_team(team_id: int):
    with Session(engine) as session:
        team = session.get(Team, team_id)
        return team
@app.post("/teams/")
def create_team(team: Team):
    with Session(engine) as session:
        session.add(team)
        session.commit()
        session.refresh(team)
        return team
@app.put("/teams/{team_id}")
def update_team(team_id: int, updated_team: Team):
    with Session(engine) as session:
        team = session.get(Team, team_id)
        if not team:
            return {"error": "Team not found"}

        team.name = updated_team.name
        team.city = updated_team.city

        session.add(team)
        session.commit()
        session.refresh(team)
        return team


@app.delete("/teams/{team_id}")
def delete_team(team_id: int):
    with Session(engine) as session:
        team = session.get(Team, team_id)
        if not team:
            return {"error": "Team not found"}

        session.delete(team)
        session.commit()
        return {"msg": "Team deleted"}


@app.post("/players/")
def create_player(player: Player):
    with Session(engine) as session:
        session.add(player)
        session.commit()
        session.refresh(player)
        return player


@app.get("/players/")
def read_players():
    with Session(engine) as session:
        players = session.exec(select(Player)).all()
        return players


@app.get("/players/{player_id}")
def get_player(player_id: int):
    with Session(engine) as session:
        player = session.get(Player, player_id)
        return player


@app.put("/players/{player_id}")
def update_player(player_id: int, updated_player: Player):
    with Session(engine) as session:
        player = session.get(Player, player_id)
        if not player:
            return {"error": "Player not found"}

        player.name = updated_player.name
        player.position = updated_player.position
        player.team_id = updated_player.team_id

        session.add(player)
        session.commit()
        session.refresh(player)
        return player


@app.delete("/players/{player_id}")
def delete_player(player_id: int):
    with Session(engine) as session:
        player = session.get(Player, player_id)
        if not player:
            return {"error": "Player not found"}

        session.delete(player)
        session.commit()
        return {"msg": "Player deleted"}