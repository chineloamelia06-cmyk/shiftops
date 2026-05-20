from datetime import datetime

HOURLY_RATE = 27.00

name = "Richmond"
hours_worked = 37.5
study_hours = 12

regular_hours = min(hours_worked, 40)
overtime_hours = max(hours_worked - 40, 0)

regular_pay = regular_hours * HOURLY_RATE
overtime_pay = overtime_hours * HOURLY_RATE * 1.5
total_pay = regular_pay + overtime_pay

print("ShiftOps Weekly Report")
print("----------------------")
print(f"Name: {name}")
print(f"Date: {datetime.now().strftime('%Y-%m-%d')}")
print(f"Regular hours: {regular_hours}")
print(f"Overtime hours: {overtime_hours}")
print(f"Estimated pay: ${total_pay:.2f}")
print(f"Study hours: {study_hours}")
print("Study status: On track" if study_hours >= 10 else "Study status: Needs more study time")
