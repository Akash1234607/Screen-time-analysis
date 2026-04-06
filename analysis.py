import pandas as pd
import matplotlib.pyplot as plt

# Create dataset
data = {
    "date": [
        "2026-04-01","2026-04-01","2026-04-01","2026-04-01","2026-04-01"
    ],
    
    "app_name": [
        "Instagram","YouTube","WhatsApp","VS Code","Chrome"
    ],
    
    "category": [
        "Social","Entertainment","Communication","Productivity","Work"
    ],
    
    "usage_minutes": [
        120, 180, 90, 60, 100
    ]
}

# Convert to DataFrame
df = pd.DataFrame(data)

# Show dataset
print("Dataset:")
print(df)

# Create bar chart
plt.figure(figsize=(8,5))
df.plot(kind="bar", x="app_name", y="usage_minutes", legend=False)

plt.title("Screen Time Usage")
plt.xlabel("Apps")
plt.ylabel("Minutes")

plt.show()