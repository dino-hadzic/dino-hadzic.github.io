# Brute force: Pythonov modul calendar složi svaki list kalendara (tjedan počinje ponedjeljkom),
# a mi samo prebrojimo retke.
import calendar
import sys

y = int(sys.stdin.readline())
kal = calendar.Calendar(firstweekday=calendar.MONDAY)
print(sum(len(kal.monthdayscalendar(y, m)) for m in range(1, 13)))
