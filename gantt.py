import matplotlib.pyplot as plt
import matplotlib.dates as mdates
from datetime import datetime, timedelta

# Define task names and time ranges
tasks = [
    ("Planning", "2025-05-25", "2025-06-10"),
    ("Design", "2025-06-10", "2025-06-30"),
    ("Development", "2025-06-30", "2025-08-15"),
    ("Testing", "2025-07-20", "2025-09-01"),  # starts mid-development
    ("Review", "2025-09-01", "2025-09-10"),
    ("Documentation", "2025-06-05", "2025-09-10"),  # starts near end of Planning
]

# Convert dates and reverse task list for better visual alignment
task_names = [task[0] for task in tasks][::-1]
start_dates = [datetime.strptime(task[1], "%Y-%m-%d") for task in tasks][::-1]
end_dates = [datetime.strptime(task[2], "%Y-%m-%d") for task in tasks][::-1]
durations = [(end - start).days for start, end in zip(start_dates, end_dates)]

# Create the Gantt chart
fig, ax = plt.subplots(figsize=(12, 6))
colors = plt.cm.Paired(range(len(tasks)))

for i, (start, duration, color) in enumerate(zip(start_dates, durations, colors)):
    ax.barh(i, duration, left=start, color=color, edgecolor='black')
    ax.text(start + timedelta(days=duration / 10), i, 
            f"{start.strftime('%b %d')} → {end_dates[i].strftime('%b %d')}",
            va='center', ha='left', fontsize=9)

# Formatting
ax.set_yticks(range(len(tasks)))
ax.set_yticklabels(task_names)
ax.invert_yaxis()
ax.xaxis.set_major_locator(mdates.WeekdayLocator(interval=1))
ax.xaxis.set_major_formatter(mdates.DateFormatter('%b %d'))
plt.xticks(rotation=45)
plt.title("Gantt Chart — Project Timeline (Late May → Mid Sep 2025)", fontsize=14)
plt.xlabel("Timeline")
plt.tight_layout()
plt.grid(axis='x', linestyle='--', alpha=0.7)

plt.show()
