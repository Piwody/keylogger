import keyboard
text = ""

rec = keyboard.record(until='Enter')
for e in rec:
    if e.event_type == "down":
        text += e.name if len(e.name) == 1 else f" {e.name} "

with open("log.txt", "a") as f:
    f.write(text + "\n")