import time

string = input("enter for which we have to countdown:")

unit = input("enter unit (m for minutes / s for seconds):")
number = int(input("enter the counter number:"))

if unit == "m":
    count = number * 60
else:
    count = number

while count > 0:
    mins, secs = divmod(count, 60)
    print(f"{mins:02d}:{secs:02d}")
    time.sleep(1)
    count -= 1

print("woah!", string, "☺️")