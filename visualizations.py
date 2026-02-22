import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns

# Load cleaned data
df = pd.read_csv("data/cleaned_tiktok_data.csv")

### Engagement by Day of Week ###
# Compute Average Engagement Rate per Day
day_avg = df.groupby("day_of_week")["engagement_rate"].mean()
# Reorder days properly:
order = ["Monday", "Tuesday", "Wednesday", "Thursday", 
         "Friday", "Saturday", "Sunday"]

day_avg = day_avg.reindex(order)

# Convert to percent for readability
day_avg_percent = day_avg * 100

# Plot Line Graph
plt.figure(figsize=(8,5))
plt.plot(order, day_avg_percent, marker='o')
plt.ylim(day_avg_percent.min() - 0.1, day_avg_percent.max() + 0.1)
plt.title("Average Engagement Rate by Day of Week")
plt.xlabel("Day of Week")
plt.ylabel("Average Engagement Rate (%)")
plt.xticks(rotation=45)

# Add value labels
for i, v in enumerate(day_avg_percent):
    plt.text(i, v, f"{v:.2f}%", ha='center', va='bottom')

plt.tight_layout()
plt.show()

### Engagement by Hour of Day ###
# Group by Hour (0–23)
hour_avg = df.groupby("upload_hour")["engagement_rate"].mean()

# Convert to percent for consistency
hour_avg_percent = hour_avg * 100

# Plot Line Graph
plt.figure(figsize=(10,5))
plt.plot(hour_avg_percent.index, hour_avg_percent.values, marker='o')
plt.title("Average Engagement Rate by Hour of Day")
plt.xlabel("Hour of Day (0–23)")
plt.ylabel("Average Engagement Rate (%)")
plt.xticks(range(0,24))
plt.tight_layout()
plt.show()

### Combined Heatmap (Day vs Hour) ###
# Create Pivot Table
heatmap_data = df.pivot_table(
    values="engagement_rate",
    index="day_of_week",
    columns="upload_hour",
    aggfunc="mean"
)
# Reorder days
heatmap_data = heatmap_data.reindex(order)

# Plot Heatmap
plt.figure(figsize=(12,6))
sns.heatmap(heatmap_data, cmap="YlOrRd")
plt.title("Engagement Rate by Day and Hour")
plt.xlabel("Hour of Day")
plt.ylabel("Day of Week")
plt.tight_layout()
plt.show()