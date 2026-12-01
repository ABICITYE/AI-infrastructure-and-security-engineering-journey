total_hours = input("Enter total hours: ")
total_hours = float(total_hours)
total_downtime = input("Enter total downtime: ")
total_downtime = float(total_downtime)
uptime = total_hours - total_downtime
availability = (uptime / total_hours) * 100
print(f"Uptime: {uptime} hours")
print(f"Availability: {availability:.2f}%")

