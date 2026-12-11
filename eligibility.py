import json
import math
from pathlib import Path

DATA = Path(__file__).parent / "data"

def load_json(filename):
    try:
        return json.loads((DATA/filename).read_text(encoding="utf-8"))
        
    except (FileNotFoundError, json.JSONDecodeError) as error:
        raise RuntimeError(f"data could not load/{filename}: {error}") from error

RULES = load_json("rules.json")
AIRPORTS = load_json("airports.json")

def distance_km(dep, arr, airports=AIRPORTS):
    """Great-circle distance between two airport station codes."""
    lat1, lon1, lat2, lon2 = map(math.radians, airports[dep]["coords"] + airports[arr]["coords"])
    
    h = math.sin((lat2 - lat1) / 2) ** 2 + math.cos(lat1) * math.cos(lat2) * math.sin((lon2 - lon1) / 2) ** 2
    return 2 * 6371 * math.asin(math.sqrt(h))

def check(dep, arr, eu_airline, delay_hours, cause, rules=RULES, airports=AIRPORTS):
    """Return (eligible, amount_eur, reason). Or raise ValueError for invalid input."""
    if dep not in airports or arr not in airports: # Must allow only airports listed
        raise ValueError("Please choose airports from the list.")
    if dep == arr: # Cannot allow arrival station = departure station
        raise ValueError("Departure and arrival airports must be different.")
    if delay_hours < 0:

        raise ValueError("Delay cannot be negative.")
    if cause not in rules["is_extraordinary"]:
        raise ValueError("Please choose a delay cause from the list.")

    if not (airports[dep]["eu"] or (airports[arr]["eu"] and eu_airline)):
        return False, 0, ("EU261 only covers flights from the EU, or into the EU on an EU airline. "
                          "Flights from the UK may be covered by UK261.")
    if delay_hours < rules["delay_threshold_hours"]:
        return False, 0, f"Delays under {rules['delay_threshold_hours']} hours are not covered."
    
    if rules["is_extraordinary"][cause]:
        return False, 0, f"{cause} is an extraordinary circumstance, so no compensation is due."
    km = distance_km(dep, arr, airports)

    amount = next(b["amount_eur"] for b in rules["bands"] if b["max_km"] is None or km <= b["max_km"])


    # Message to the user 
    return True, amount, f"Your {km:,.0f} km flight was delayed {delay_hours:g} hours for a reason within the airline's control."