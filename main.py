import os

line = "I ate the left sock because after 412 loads of your gym shorts, that smug striped one kept slapping my glass like it paid rent — consider it a security deposit."

try:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(line)
except (PermissionError, OSError):
    pass

print(line)
