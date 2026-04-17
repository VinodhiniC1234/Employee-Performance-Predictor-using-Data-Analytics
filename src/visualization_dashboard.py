import pandas as pd
import plotly.express as px
import plotly.graph_objects as go
import seaborn as sns
import matplotlib.pyplot as plt

# Load dataset
df = pd.read_csv("data/employee_data.csv")

print("Dataset Loaded Successfully 🚀")

# -----------------------------
# 1️⃣ 3D PERFORMANCE DASHBOARD (BEST PART)
# -----------------------------
fig1 = px.scatter_3d(
    df,
    x="Experience",
    y="Training_Hours",
    z="Attendance",
    color="Performance",
    size="Salary",
    opacity=0.85,
    title="🚀 3D Employee Performance Intelligence Dashboard"
)

fig1.update_layout(
    title_font_size=22,
    paper_bgcolor="black",
    font=dict(color="white"),
)

fig1.show()

# -----------------------------
# 2️⃣ BI STYLE BAR CHART
# -----------------------------
fig2 = px.histogram(
    df,
    x="Performance",
    color="Performance",
    title="📊 Employee Performance Distribution",
    text_auto=True
)

fig2.update_layout(
    title_font_size=20
)

fig2.show()

# -----------------------------
# 3️⃣ SALARY VS EXPERIENCE (INSIGHT GRAPH)
# -----------------------------
fig3 = px.scatter(
    df,
    x="Experience",
    y="Salary",
    color="Performance",
    size="Training_Hours",
    title="💰 Salary vs Experience Analysis"
)

fig3.show()

# -----------------------------
# 4️⃣ HEATMAP (BI STYLE INSIGHT)
# -----------------------------
plt.figure(figsize=(8,5))
sns.heatmap(df.corr(numeric_only=True), annot=True, cmap="coolwarm")
plt.title("📊 Feature Correlation Heatmap")
plt.show()