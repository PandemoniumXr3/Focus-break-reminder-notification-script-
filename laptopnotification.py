import random
import time
from datetime import date
from plyer import notification
import winsound

total_blocks = 0
WORK_MINUTES = 25
block = 1
moder = "LEARNING"
current_day = date.today()

notification.notify(
    title="Focus System gestart ⚡",
    message=f"Start in {moder} mode",
    timeout=10
)

BREAK_MESSAGE = [
    "Water pakken 💧",
    "Schouders losmaken 🫀",
    "2 minuten lopen 🚶",
    "Even weg van je scherm 👀",
    "Adem. Reboot. go.⚙️"
]

print("SCRIPT STARTED ⚡")

while True:
    if date.today() != current_day:
        current_day = date.today()
        total_blocks = 0
        block = 1
        moder = "LEARNING"

        notification.notify(
            title="Nieuwe dag 🌅",
            message="Totaal blokken reset naar 0",
            timeout=10
        )

    for i in range(int(WORK_MINUTES * 60), 0, -1):
        print(f"{moder} | Blok {block}/3 | Totaal vandaag {total_blocks} | {i//60}:{i%60:02d}", end="\r")
        time.sleep(1)

    winsound.Beep(1000, 1000)

    total_blocks += 1

    notification.notify(
        title=f"{moder} | Blok {block}/3 | Totaal {total_blocks} ✅⚡",
        message=f"{random.choice(BREAK_MESSAGE)}\nTotaal vandaag: {total_blocks}",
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

        # reset block count for the next mode and continue

        block = 1