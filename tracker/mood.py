from collections import Counter
from utils.helpers import get_today
from tracker.storage import save_data

MOOD_OPTIONS=["Happy","Sad","Tired","Energetic","Stressed","Calm","Anxious","Excited"]

def log_mood(data:dict)->None:
    print("\n Log Today's Mood")
    today=get_today()
    if today in data["moods"]:
        existing=data["moods"][today]
        overwrite=input(f"You already logged '{existing}' today. Overwrite? (y/n): ").strip().lower()
        if overwrite!="y":
            return
    print("Moods:")
    for i,mood in enumerate(MOOD_OPTIONS,1):
        print(f" {i}.{mood}")
    while True:
        raw = input("Choose a mood (number):").strip()
        if raw.isdigit() and 1<= int(raw) <=len(MOOD_OPTIONS):
            chosen=MOOD_OPTIONS[int(raw)-1]
            data["moods"][today]=chosen
            save_data(data)
            print(f"Logged:{today}.{chosen}")
            return
        print(f"Enter a number between 1 and {len(MOOD_OPTIONS)}")
def view_mood_history(data:dict)->None:
    print("\n Mood History")
    moods=data["moods"]
    if not moods:
        print("No moods have logged yet.")
        return
    print(f"{'Date':<14} Mood")
    print("-"*28)
    for date,mood in sorted(moods.items()):
        print(f"{date:<14}{mood}")
    
def analyze_moods(data:dict)->None:
    print("\n Mood Analysis")
    moods= data["moods"]
    if not moods:
        print("No moods have logged yet.")
        return
    counts=Counter(moods.values())
    total= sum(counts.values())
    max_count=max(counts.values())
    bar_width=28
    print(f"{'Mood':<12} {'Days':>4} Chart")
    print("-"*50)
    for mood in MOOD_OPTIONS:
        count=counts.get(mood,0)
        if count==0:
            continue
        bar="█"*int((count/max_count)*bar_width)
        pct=(count/total)*100
        print(f"{mood:<12}{count:>3}x{bar}{pct:.0f}%")
    top_mood,top_count=counts.most_common(1)[0]
    print(f"\nMost common mood overall:{top_mood}({top_count}day(s))")

    from datetime import datetime,timedelta
    today=datetime.today()
    week_moods= [
        moods[(today-timedelta(days=i)).strftime("%Y-%m-%d")]
        for i in range(7)
        if (today-timedelta(days=i)).strftime("%Y-%m-%d") in moods]
    if week_moods:
        week_counts=Counter(week_moods)
        week_top=week_counts.most_common(1)[0]
        print(f"\nThis week's most common mood:{week_top[0]}({week_top[1]}day(s))")


