import requests

BASE_URL = "http://127.0.0.1:8000"



def get_teams():
    r = requests.get(f"{BASE_URL}/teams/")
    print("GET teams:", r.json())

def get_team():
    r = requests.get(f"{BASE_URL}/teams/1")
    print("GET team 1:", r.json())

def create_team():
    data = {"name": "CNAB", "city": "Barcelona"}
    r = requests.post(f"{BASE_URL}/teams/", json=data)
    print("POST team:", r.json())

def update_team():
    data = {"name": "CNC", "city": "Madrid"}
    r = requests.put(f"{BASE_URL}/teams/1", json=data)
    print("PUT team:", r.json())

def delete_team():
    r = requests.delete(f"{BASE_URL}/teams/2")
    print("DELETE team:", r.json())




def get_players():
    r = requests.get(f"{BASE_URL}/players/")
    print("GET players:", r.json())

def get_player():
    r = requests.get(f"{BASE_URL}/players/1")
    print("GET player 1:", r.json())

def create_player():
    data = {"name": "Juan", "position": "boya", "team_id": 1}
    r = requests.post(f"{BASE_URL}/players/", json=data)
    print("POST player:", r.json())

def update_player():
    data = {"name": "Pedro", "position": "4", "team_id": 1}
    r = requests.put(f"{BASE_URL}/players/1", json=data)
    print("PUT player:", r.json())

def delete_player():
    r = requests.delete(f"{BASE_URL}/players/2")
    print("DELETE player:", r.json())


if __name__ == "__main__":
    get_teams()
    get_team()
    create_team()
    update_team()
    delete_team()

    get_players()
    get_player()
    create_player()
    update_player()
    delete_player()