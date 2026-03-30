import random
import time
from plyer import notification

WORK_MINUTES = 25 #verander naar 50 als ik 50 min wil ipv 25 focus
block = 1
moder = "LEARNING"

BREAK_MESSAGE = [
    "Water pakken 💧",
    "Schouders losmaken 🫀",
    "2 minuten lopen 🚶",
    "Even weg van je scherm 👀",
    "Adem. Reboot. go.⚙️"
]

while True:
    time.sleep(WORK_MINUTES * 60) # wait for 25 min (1500 sec)

    notification.notify(
        title=f"{moder} | Blok {block} klaar! ✅⚡",
        message=random.choice(BREAK_MESSAGE),
        timeout=30
    )

    block += 1

    if block > 3:
        if moder == "LEARNING":
            moder = "BUILDING"
        else:
            moder = "LEARNING"

        notification.notify(
            title="3 Focus Blocks done! 🏆",
            message=f"Goed bezig! Nu wisselen naar {moder} mode 🛠️",
            timeout=30
        )

        block = 1

        print("SCRIPT STARTED ⚡")