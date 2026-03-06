import json
import os
DATA_FILE = os.path.join(os.path.dirname(__file__),"..","data.json")
DEFAULT_DATA = {
    "last_period": None,
    "cycle_length": 28,
    "period_length": 5,
    "moods": {}
}

def load_data()-> dict:
    if not os.path.exists(DATA_FILE):
        return DEFAULT_DATA.copy()
    with  open(DATA_FILE,"r") as file:
        return json.load(file)
    
def save_data(data: dict) -> None:
    """Save user data to data.json."""
    with open(DATA_FILE, "w") as file:
        json.dump(data,file,indent=4)
        
