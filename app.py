import streamlit as st
import pandas as pd
import joblib
import matplotlib.pyplot as plt

# -------------------------------------------------
# Page Configuration
# -------------------------------------------------
st.set_page_config(
    page_title="Titanic Survival Prediction",
    layout="wide"
)

st.title("🚢 Titanic Survival Prediction System")
st.write("Filter, sort, visualize, and download passenger survival predictions")

# -------------------------------------------------
# Load Trained Model
# -------------------------------------------------
model = joblib.load("models/random_forest_model.pkl")

# -------------------------------------------------
# Load Encoded Dataset
# -------------------------------------------------
data = pd.read_csv("data/featured_train.csv")

# -------------------------------------------------
# Human-Readable Mappings
# -------------------------------------------------
sex_mapping = {"Female": 0, "Male": 1}
reverse_sex_mapping = {0: "Female", 1: "Male"}

survival_mapping = {0: "Not Survived", 1: "Survived"}

# -------------------------------------------------
# Sidebar Filters
# -------------------------------------------------
st.sidebar.header("🔍 Filter Passengers")

pclass = st.sidebar.multiselect(
    "Select Passenger Class",
    options=sorted(data["Pclass"].unique()),
    default=sorted(data["Pclass"].unique())
)

selected_gender_labels = st.sidebar.multiselect(
    "Select Gender",
    options=["Female", "Male"],
    default=["Female", "Male"]
)
selected_gender = [sex_mapping[g] for g in selected_gender_labels]

age_min, age_max = st.sidebar.slider(
    "Select Age Range",
    int(data["Age"].min()),
    int(data["Age"].max()),
    (20, 50)
)

# -------------------------------------------------
# Apply Filters
# -------------------------------------------------
filtered_data = data[
    (data["Pclass"].isin(pclass)) &
    (data["Sex"].isin(selected_gender)) &
    (data["Age"] >= age_min) &
    (data["Age"] <= age_max)
]

# -------------------------------------------------
# Model Predictions
# -------------------------------------------------
X = filtered_data.drop("Survived", axis=1)

filtered_data["Predicted_Survival"] = model.predict(X)
filtered_data["Survival_Probability"] = model.predict_proba(X)[:, 1]

# -------------------------------------------------
# Human-Readable Output
# -------------------------------------------------
filtered_data["Gender"] = filtered_data["Sex"].map(reverse_sex_mapping)
filtered_data["Survival Status"] = filtered_data["Predicted_Survival"].map(survival_mapping)
filtered_data["Survival Probability (%)"] = (
    filtered_data["Survival_Probability"] * 100
).round(2)

# -------------------------------------------------
# Sorting
# -------------------------------------------------
st.sidebar.header("📊 Sort Results")

sort_column = st.sidebar.selectbox(
    "Sort By",
    ["Survival Probability (%)", "Age", "Fare"]
)

sort_order = st.sidebar.radio(
    "Sort Order",
    ["Descending", "Ascending"]
)

ascending = True if sort_order == "Ascending" else False

filtered_data = filtered_data.sort_values(
    by=sort_column,
    ascending=ascending
)

# -------------------------------------------------
# Display Table
# -------------------------------------------------
st.subheader("📋 Filtered Passenger Predictions")
st.write(f"Showing **{len(filtered_data)}** passengers")

display_df = filtered_data[
    ["Pclass", "Gender", "Age", "Fare", "Survival Status", "Survival Probability (%)"]
]

st.dataframe(display_df, use_container_width=True)

# -------------------------------------------------
# Download CSV Button
# -------------------------------------------------
st.download_button(
    label="⬇ Download Filtered Predictions as CSV",
    data=display_df.to_csv(index=False),
    file_name="titanic_filtered_predictions.csv",
    mime="text/csv"
)

# -------------------------------------------------
# Charts Section
# -------------------------------------------------
st.subheader("📊 Visual Insights")

col1, col2 = st.columns(2)

# -------------------------------------------------
# Chart 1: Survival Status Pie Chart (NEW)
# -------------------------------------------------
with col1:
    st.markdown("### Survival Distribution")
    survival_counts = filtered_data["Survival Status"].value_counts()

    fig, ax = plt.subplots()
    ax.pie(
        survival_counts,
        labels=survival_counts.index,
        autopct="%1.1f%%",
        startangle=90
    )
    ax.axis("equal")
    st.pyplot(fig)

# -------------------------------------------------
# Chart 2: Survival by Gender (UNCHANGED)
# -------------------------------------------------
with col2:
    st.markdown("### Survival by Gender")
    gender_survival = (
        filtered_data.groupby("Gender")["Survival Probability (%)"]
        .mean()
        .round(2)
    )
    st.bar_chart(gender_survival)

# -------------------------------------------------
# Chart 3: Survival Probability by Passenger Class (BAR CHART)
# -------------------------------------------------
st.markdown("### Average Survival Probability by Passenger Class")

class_survival = (
    filtered_data.groupby("Pclass")["Survival Probability (%)"]
    .mean()
    .round(2)
)

st.bar_chart(class_survival)

# -------------------------------------------------
# Chart 4: Age Group vs Survival Probability (BINNED BAR CHART)
# -------------------------------------------------
st.markdown("### Survival Probability by Age Group")

bins = [0, 10, 20, 30, 40, 50, 60, 80]
labels = ["0–10", "11–20", "21–30", "31–40", "41–50", "51–60", "60+"]

filtered_data["Age Group"] = pd.cut(
    filtered_data["Age"],
    bins=bins,
    labels=labels,
    include_lowest=True
)

age_group_survival = (
    filtered_data.groupby("Age Group")["Survival Probability (%)"]
    .mean()
    .round(2)
)

st.bar_chart(age_group_survival)
