from tracker.storage import load_data
from tracker.cycle import add_period_date, show_predictions, check_today_status
from tracker.mood import log_mood, view_mood_history, analyze_moods


def show_menu() -> None:
    print("\n"+"-" * 30)
    print("Period and Mood Tracker")
    print("-" * 30)
    print("1. Add/Update Period Date")
    print("2. Log Today's Mood:")
    print("3. Show Cycle Predictions")
    print("4. View Mood History")
    print("5. Mood Analysis & Chart")
    print("6. Exit")
    print("-" * 30)

def main() -> None:
    print("\n Welcome to your Period and Mood Tracker!")
    #Load data 
    data= load_data()
    #Check today's status
    check_today_status(data)
    #Actions mapping
    actions = {
        "1": lambda : add_period_date(data),
        "2": lambda : log_mood(data),
        "3": lambda : show_predictions(data),
        "4": lambda : view_mood_history(data),
        "5": lambda : analyze_moods(data)
    }

    #menu loop
    while True:
        show_menu()
        choice= input("Choose an option: ").strip()
        if choice == "6":
            print("\n Take care!")
            break
        elif choice in actions:
            actions[choice]()
        else:
            print("Invalid option. Please choose 1-6.")

if __name__ =="__main__":
    main()