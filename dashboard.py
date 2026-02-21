import os
import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns
import plotly.express as px

# =========================
# Paths & Setup
# =========================
BASE_DIR = os.path.dirname(os.path.abspath(__file__))
DATA_PATH = os.path.join(BASE_DIR, "data", "sales_data.csv")
VIS_PATH = os.path.join(BASE_DIR, "visualizations")

os.makedirs(VIS_PATH, exist_ok=True)

# =========================
# Load Data
# =========================
print("Data loaded")
df = pd.read_csv(r"C:\Users\91861\OneDrive\Documents\Developer_arena\week6\sales_data.csv")
df["Date"] = pd.to_datetime(df["Date"], errors="coerce")

sns.set_theme(style="whitegrid")

# =========================
# 1. Boxplot
# =========================
plt.figure(figsize=(10,6))
sns.boxplot(data=df, x='Product', y='Total_Sales')
plt.title("Sales Distribution by Product")
plt.xticks(rotation=45)
plt.tight_layout()
plt.savefig(os.path.join(VIS_PATH, "boxplot.png"))
plt.show()

# =========================
# 2. Violin Plot
# =========================
plt.figure(figsize=(10,6))
sns.violinplot(data=df, x='Region', y='Total_Sales')
plt.title("Sales Density by Region")
plt.tight_layout()
plt.savefig(os.path.join(VIS_PATH, "violinplot.png"))
plt.show()

# =========================
# 3. Correlation Heatmap
# =========================
plt.figure(figsize=(8,6))
corr = df[['Quantity','Price','Total_Sales']].corr()
sns.heatmap(corr, annot=True, cmap='coolwarm', fmt=".2f")
plt.title("Correlation Heatmap")
plt.tight_layout()
plt.savefig(os.path.join(VIS_PATH, "heatmap.png"))
plt.show()

# =========================
# 4. Sales Trend
# =========================
plt.figure(figsize=(10,6))
sns.lineplot(data=df, x='Date', y='Total_Sales')
plt.title("Sales Trend Over Time")
plt.tight_layout()
plt.savefig(os.path.join(VIS_PATH, "trend.png"))
plt.show()

# =========================
# 5. Interactive Plotly Dashboard Chart
# =========================
fig = px.bar(
    df,
    x="Product",
    y="Total_Sales",
    color="Region",
    hover_data=["Customer_ID", "Quantity", "Price"],
    title="Interactive Sales Dashboard"
)

fig.write_html(os.path.join(VIS_PATH, "interactive_dashboard.html"))
fig.show()

print("Dashboard generated successfully!")
print("Visualizations saved in visualizations/ folder")
