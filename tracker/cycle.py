from datetime import timedelta
from utils.helpers import parse_date, format_date, validate_date, get_today
from tracker.storage import load_data, save_data

def predict_next_period(last_date_str: str, cycle_length: int):
    last_date= parse_date(last_date_str)
    return last_date + timedelta(days=cycle_length)

def calculate_ovulation(next_period):
    return next_period - timedelta(days=14)

def calculate_fertile_window(ovulation_day):
    fertile_start = ovulation_day - timedelta(days=2)
    fertile_end = ovulation_day + timedelta(days=2)
    return fertile_start, fertile_end

def get_all_predictions(data:dict)->dict | None:
    if not data.get("last_period"):
        return None
    last_str= data["last_period"]
    cycle_len= int(data["cycle_length"])
    period_len= int(data["period_length"])
    last_date= parse_date(last_str)

    next_period = predict_next_period(last_str,cycle_len)
    ovulation_day = calculate_ovulation(next_period)
    fertile_start,fertile_end = calculate_fertile_window(ovulation_day)
    period_end = next_period + timedelta(days= period_len-1)

    return {
        "last_period_start": last_date,
        "last_period_end": last_date + timedelta(days=period_len-1),
        "next_period_start": next_period,
        "next_period_end": period_end,
        "ovulation_day": ovulation_day,
        "fertile_start": fertile_start,
        "fertile_end": fertile_end
    }

def add_period_date(data:dict)->None:
    while True:
        raw = input("  Enter last period start date (YYYY-MM-DD): ").strip()
        if validate_date(raw):
            data["last_period"]=raw
            break
        print("  ✗ Invalid date format. Please enter in YYYY-MM-DD format.")

    while True:
        raw = input(f"  Enter average cycle length in days [{data['cycle_length']}]:").strip()
        if raw == "": break
        if raw.isdigit() and 15 <= int(raw) <= 60:
            data["cycle_length"]= int(raw)
            break
        print("  ✗ Please enter a number between 15 and 60.")

    while True:
        raw = input(f"Enter your average period length in days [{data['period_length']}]:").strip()
        if raw == "": break
        if raw.isdigit() and 1 <= int(raw) <=14:
            data["period_length"]= int(raw)
            break
        print("  ✗ Please enter a number between 1 and 14.")

    save_data(data)
    print("  ✓ Saved!")

def show_predictions(data:dict)->None:
    from utils.helpers import format_output
    print("\n📅 Cycle Predictions")
    preds = get_all_predictions(data)
    if not preds:
        print("  ✗ No period date saved yet. Use option 1 first.")
        return
    print(format_output("Last period started:", format_date(preds["last_period_start"])))
    print(format_output("Last period ends:", format_date(preds["last_period_end"])))
    print(format_output("Next period:" ,format_date(preds["next_period_start"])))
    print(format_output("Ovulation day:", format_date(preds["ovulation_day"])))  
    print(format_output("Fertile window:", f"{format_date(preds['fertile_start'])} – {format_date(preds['fertile_end'])}"))

def check_today_status(data: dict) -> None:
    from datetime import datetime 
    preds = get_all_predictions(data) 
    if preds is None:
        return 
    if "next_period" not in preds:
        return
    today = datetime.today().replace(hour=0, minute=0, second=0, microsecond=0) 
    days_to_next = (preds["next_period"] - today).days 
    if days_to_next == 0: 
        print("🩸 Reminder: Your period may start TODAY.") 
    elif 0 < days_to_next <= 2: 
        print(f" Heads up: Your period is expected in {days_to_next} day(s).") 
    if preds["fertile_start"] <= today <= preds["fertile_end"]: 
        if today == preds["ovulation"]: 
            print("🌿 Today is your estimated ovulation day.") 
        else: 
            print("🌿 You are currently in your fertile window.")
