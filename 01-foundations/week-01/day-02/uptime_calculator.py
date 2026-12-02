total_hours = input("Enter total hours: ")
total_hours = float(total_hours)
total_downtime = input("Enter total downtime: ")
total_downtime = float(total_downtime)
uptime = total_hours - total_downtime
if total_hours <= 0:
    print("Error: Total hours must be a positive number.")
elif total_downtime < 0:
    print("Error: downtime cannot be negative.")
elif total_downtime > total_hours:
    print("Error: Downtime cannot exceed total hours.")
else:
    availability = (uptime / total_hours) * 100
    print(f"Uptime: {uptime} hours")
    print(f"Availability: {availability:.2f}%")
    

