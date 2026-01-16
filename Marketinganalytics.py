import pandas as pd
import matplotlib.pyplot as plt

# Load the dataset (ensure the path is correct for your environment)
df = pd.read_csv("/Users/raulspano/Desktop/Progetto ML/survey_clean.csv")

# Data Cleaning and Preparation
# Remove extra whitespaces to ensure mapping works correctly
col_q10 = "q10_5_star_meaning_in_a_small_historic_town"
df[col_q10] = df[col_q10].astype(str).str.strip()

# Create a list of unique categories to assign numerical IDs
categories = sorted(df[col_q10].unique())
numerical_mapping = {cat: i+1 for i, cat in enumerate(categories)}

# Print the legend in the console for reference
print("LEGEND CATEGORY:")
for cat, num in numerical_mapping.items():
    print(f"{num}: {cat}")

# --- CHART 1: General Distribution (Absolute Frequencies) ---
counts = df[col_q10].value_counts().sort_index()
# Map categories to numbers (1, 2, 3...) for a cleaner X-axis
counts.index = [numerical_mapping[x] for x in counts.index]

plt.figure(figsize=(10, 6)) 
ax = counts.plot(kind="bar", color='skyblue', edgecolor='black', width=0.6)

# Add data labels on top of each bar
for p in ax.patches:
    ax.annotate(str(int(p.get_height())), 
                (p.get_x() + p.get_width() / 2., p.get_height()), 
                ha='center', va='center', xytext=(0, 10), textcoords='offset points')

plt.title("Distribution: Meaning of '5-star' (Total Sample)", fontsize=14)
plt.ylabel("Number of Answers")
plt.xlabel("Category (Refer to Legend)")
plt.xticks(rotation=0) 
plt.grid(axis='y', linestyle='--', alpha=0.7)
plt.tight_layout()
plt.savefig("graph_1_distribution.png") 
plt.show()

# --- CHART 2: Budget Analysis (Stacked Bar Chart) ---
# Use numerical IDs to avoid overcrowding the X-axis
df['q10_num'] = df[col_q10].map(numerical_mapping)
pivot_budget = df.groupby("budget_mid_eur")['q10_num'].value_counts(normalize=True).unstack(fill_value=0)

# Wider figure for better readability of budget levels
ax2 = pivot_budget.plot(kind="bar", stacked=True, figsize=(14, 7), colormap="viridis", edgecolor='white')

plt.title("5-star Meaning Split by Budget Level", fontsize=14)
plt.ylabel("Proportion (0.0 - 1.0)")
plt.xlabel("Average Budget (EUR)")
plt.legend(title="Category", labels=[f"Cat {int(c)}" for c in pivot_budget.columns], 
           bbox_to_anchor=(1.05, 1), loc='upper left')
plt.xticks(rotation=0) 
plt.tight_layout()
plt.savefig("graph_2_budget.png") 
plt.show()


# --- CHART 3: Key Drivers for 9-10 Rating ---
positioning_data = {
    "Responsive staff & problem solving": df[
        "q12_rating_driver__highly_responsive_staff_problem_solving"
    ].mean(),
    "Personalized concierge": df[
        "q12_rating_driver__personalized_concierge_planning"
    ].mean(),
    "High-quality breakfast": df[
        "q12_rating_driver__high_quality_breakfast"
    ].mean(),
    "Quiet & soundproof rooms": df[
        "q12_rating_driver__quiet_rooms_soundproofing"
    ].mean()
}

pos_df = pd.Series(positioning_data)

plt.figure(figsize=(10, 6))
pos_df.plot(kind="bar", color="salmon", edgecolor="black")
plt.title("Key Drivers Behind a 9–10 Rating (5-star Positioning)", fontsize=14)
plt.ylabel("Share of Respondents Selecting Driver")
plt.xticks(rotation=30, ha="right")
plt.tight_layout()
plt.show()


# --- CHART 4: 2D Positioning Map (Strategic View) ---
hotels = {
    "Hotel Guiderocchi": [0.8, 0.9],      # High Authenticity, Excellent Service
    "International Chains": [0.2, 0.6],   # Standardized, Good Service
    "Standard 4-star": [0.4, 0.3],        # Average on both axes
    "Boutique B&B": [0.9, 0.4]            # Authentic, but limited service
}

plt.figure(figsize=(10, 8))

# Draw axes crossing at the center (0.5)
plt.axhline(0.5, color='black', linewidth=1, linestyle='--')
plt.axvline(0.5, color='black', linewidth=1, linestyle='--')

# Plot points for each competitor
for name, coords in hotels.items():
    color = 'red' if name == "Hotel Guiderocchi" else 'blue'
    size = 200 if name == "Hotel Guiderocchi" else 100
    plt.scatter(coords[0], coords[1], s=size, color=color, edgecolors='black', zorder=5)
    plt.text(coords[0] + 0.02, coords[1] + 0.02, name, fontsize=12, fontweight='bold' if color=='red' else 'normal')

# Customize axis labels and title
plt.title("2D Positioning Map: Hotel Guiderocchi Strategy", fontsize=15, pad=20)
plt.xlabel("Authenticity & Historic Character $\longrightarrow$", fontsize=12)
plt.ylabel("Personalized Service & Experience $\longrightarrow$", fontsize=12)

# Set axis limits
plt.xlim(0, 1)
plt.ylim(0, 1)

# Remove ticks for a cleaner perceptual map look
plt.xticks([])
plt.yticks([])

# Add labels to the four quadrants
plt.text(0.05, 0.95, "Premium Service / Standardized", alpha=0.5)
plt.text(0.70, 0.95, "BOUTIQUE LUXURY", fontweight='bold', color='darkred')
plt.text(0.05, 0.05, "Mass Market / Functional", alpha=0.5)
plt.text(0.75, 0.05, "Traditional / Local", alpha=0.5)

plt.grid(False)
plt.tight_layout()
plt.show()