import pandas as pd
import plotly.express as px

# Load dataset
df = pd.read_csv("data/employee_data.csv")

# Create a readable performance label for display
df["Performance_Label"] = df["Performance"].map({
    "High": "🟢 High Performer",
    "Medium": "🟡 Medium Performer",
    "Low": "🔴 Low Performer"
})

# -----------------------------
# 3D INTERACTIVE DASHBOARD
# -----------------------------
fig = px.scatter_3d(
    df,
    x="Experience",
    y="Training_Hours",
    z="Attendance",
    color="Performance_Label",
    size="Salary",
    opacity=0.85,
    title="🚀 AI-Powered Employee Performance Intelligence Dashboard",
    hover_data={
        "Age": True,
        "Salary": True,
        "Work_Hours": True,
        "Experience": True,
        "Training_Hours": True,
        "Attendance": True
    }
)

# Layout styling (professional look)
fig.update_layout(
    title_font_size=22,
    paper_bgcolor="black",
    font=dict(color="white"),
    scene=dict(
        xaxis_title="Experience (Years)",
        yaxis_title="Training Hours",
        zaxis_title="Attendance (%)"
    )
)

fig.show()