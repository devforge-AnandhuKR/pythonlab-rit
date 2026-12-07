import datetime as dt
import time as tm

now = dt.datetime.now()

print("a) Current date and time:", now)


print("b) Current year:", now.year)


print("c) Month of the year:", now.month)


print("d) Week number of the year:", now.strftime("%U"))


print("e) Weekday of the week:", now.strftime("%A"))

print("f) Day of the year:", now.strftime("%j"))


print("g) Day of the month:", now.day)


print("h) Day of the week:", now.weekday())

