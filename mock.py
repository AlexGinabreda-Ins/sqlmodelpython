from sqlmodel import Session
from models import Team, Player
from database import engine, create_db_and_tables

def create_mock_data():
    create_db_and_tables()

    with Session(engine) as session:
        team1 = Team(name="CN Barcelona", city="Barcelona")
        team2 = Team(name="CN Sabadell", city="Sabadell")

        session.add(team1)
        session.add(team2)
        session.commit()

        player1 = Player(name="Pol", position="Portero", team_id=team1.id)
        player2 = Player(name="Alex", position="4", team_id=team1.id)
        player3 = Player(name="Marc", position="boya", team_id=team2.id)
        player4 = Player(name="Joan", position="cubre", team_id=team2.id)

        session.add(player1)
        session.add(player2)
        session.add(player3)
        session.add(player4)
        session.commit()

if __name__ == "__main__":
    create_mock_data()