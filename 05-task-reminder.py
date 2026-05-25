import time 
from plyer import notification

def remind_after(seconds,message,title = "Reminder"):
    
    """it waits for 'seconds' then shows a desktop notification"""


    print(f"Reminder set: '{message} in {seconds} seconds ({seconds/60:.1f} minutes)...'")
    time.sleep(seconds)

    try: 
        notification.notify(
            title=title,
            message= message,
            app_name= "Python Reminder",
            timeout=15,
        )
        print("Notification sent!")
    except Exception as e:
        print(f"Failed to show notification:{e}")

        print(f"REMINDER: {title} - {message}")
    
if __name__ =="__main__":

    remind_after(
        seconds=10,
        message="Quick test - Stand up, stretch, drink water",
        title="Take a Break",
    ),
    remind_after(20, "5-minute break time ! Walk around.","Pomodoro")

    
