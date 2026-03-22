import pandas as pd
import matplotlib.pyplot as plt

# Load data
df = pd.read_csv("tips.csv")

# Show first rows
print("First 5 rows:")
print(df.head())

# Basic stats
print("\nAverage total bill:", df["total_bill"].mean())
print("Average tip:", df["tip"].mean())

# Group by day
grouped = df.groupby("day")["total_bill"].mean()
print("\nAverage bill per day:")
print(grouped)

# Plot
grouped.plot(kind="bar")
plt.title("Average Bill per Day")
plt.xlabel("Day")
plt.ylabel("Average Bill")

# Save the figure so the script can run in non-interactive environments
plt.tight_layout()
out_file = "avg_bill_per_day.png"
plt.savefig(out_file)
print(f"Saved plot to {out_file}")

# Only open a GUI window when running interactively (tty)
try:
	import sys
	if sys.stdout.isatty():
		plt.show()
except Exception:
	# In case of any environment issues, we've already saved the figure
	pass