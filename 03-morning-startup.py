import webbrowser
import time
import schedule
import os

def open_morning_routine():

    print("Starting morning routine...")
# websites (Add or remove as you like)
    websites = [
        "https://mail.google.com",
        "https://www.youtube.com",
        "https://news.google.com",
        "https://www.reddit.com",
    ]

    for url in websites:
        webbrowser.open_new_tab(url)
        time.sleep(1.5) # Small delay so the browser doesn't crash


    apps_to_open = [
    "calc",
    "notepad",

]

    for app in apps_to_open:
        try:
            os.startfile(app)
            print(f"Launched: {app}")
        except Exception as e:
            print(f"Failed to launch {app}: {e}")
        time.sleep(1.5) # Small delay between app launches

print("Morning routine complete! Have a productive day")


    # Scheduling part - Choose one of the options below

    # Option 1 : Run immediately 
open_morning_routine()

    # Option 2 : Run every day at exact time
    # schedule.every().day.at("09:00").do(open_morning_routine)

    # Option 3 : Run every X minutes
    # schedule.every(10).minutes.do(open_morning_routine)

    # Option 4: Run once a week on Monday at 9 AM
    # schedule.every().monday.at("09:00").do(open_morning_routine)

print("Scheduler started. Waiting for next run time... (Ctrl+C to stop)")

while True:
    schedule.run_pending()
    time.sleep(60) # Check every 60 Seconds - Low CPU Usage
