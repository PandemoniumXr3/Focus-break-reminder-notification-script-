import random
import time
from plyer import notification
import winsound



total_blocks = 0
WORK_MINUTES = 25 #verander naar 50 als ik 50 min wil ipv 25 focus
block = 1
moder = "LEARNING"




notification.notify(
    title="Focus System gestart ⚡",
    message=f"Start in {moder} mode",
    timeout=10 )

BREAK_MESSAGE = [
    "Water pakken 💧",
    "Schouders losmaken 🫀",
    "2 minuten lopen 🚶",
    "Even weg van je scherm 👀",
    "Adem. Reboot. go.⚙️"
]

print("SCRIPT STARTED ⚡")

while True:
    for i in range(WORK_MINUTES * 60, 0, -1):
        print(f"{moder} | Blok {block} | {i//60}:{i%60:02d}", end="\r")
        time.sleep(1)



    winsound.Beep(1000, 1000) # BEEEEEPPPP SOUUUNDDDD 

    total_blocks += 1 #telt het aantal voltooide blokken



    notification.notify(
        title=f"{moder} | Blok {block} | Totaal {total_blocks} ✅⚡",
        message=f"{random.choice(BREAK_MESSAGE)}\nTotaal vandaag: {total_blocks}"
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

        