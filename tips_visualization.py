import seaborn as sns
import matplotlib.pyplot as plt

# Configure a consistent, colour-blind-friendly theme and palette
sns.set_theme(style="whitegrid", palette="colorblind")
plt.rcParams.update({
    "axes.titlesize": 12,
    "axes.titleweight": "bold",
    "axes.labelsize": 10,
    "figure.facecolor": "white",
})

# 1. Load the Tips dataset directly from Seaborn
tips = sns.load_dataset("tips")

print("Dataset shape:", tips.shape)
print(tips.head())
print("\nCorrelation matrix:")
corr_matrix = tips.select_dtypes(include="number").corr()
print(corr_matrix.round(2))

# 2. Build a 2x2 dashboard figure
fig, axes = plt.subplots(2, 2, figsize=(13, 9))
fig.suptitle(
    "Restaurant Tips Dataset: Exploratory Data Visualization",
    fontsize=15,
    fontweight="bold",
    y=0.98,
)

# Chart 1: Histogram — How are total bills distributed?
sns.histplot(
    data=tips,
    x="total_bill",
    bins=20,
    kde=True,
    color=sns.color_palette("colorblind")[0],
    ax=axes[0, 0],
)
axes[0, 0].set(
    title="Most restaurant bills fall between $10 and $25",
    xlabel="Total bill (USD)",
    ylabel="Number of meals",
)
axes[0, 0].text(
    0.5, -0.22,
    "Takeaway: Total bills are right-skewed, with the majority clustered between $10 and $25.",
    transform=axes[0, 0].transAxes,
    ha="center", va="top", fontsize=8.5, style="italic", color="#444444",
)

# Chart 2: Box Plot — Do tips differ by day of the week?
day_order = ["Thur", "Fri", "Sat", "Sun"]
sns.boxplot(
    data=tips,
    x="day",
    y="tip",
    order=day_order,
    palette="colorblind",
    hue="day",
    legend=False,
    ax=axes[0, 1],
)
axes[0, 1].set(
    title="Weekend dinners bring slightly higher median tips and more outliers",
    xlabel="Day of week",
    ylabel="Tip amount (USD)",
)
axes[0, 1].text(
    0.5, -0.22,
    "Takeaway: Saturday and Sunday show higher upper-range tips and larger outliers than weekdays.",
    transform=axes[0, 1].transAxes,
    ha="center", va="top", fontsize=8.5, style="italic", color="#444444",
)

# Chart 3: Scatter Plot — Does a bigger bill mean a bigger tip?
sns.scatterplot(
    data=tips,
    x="total_bill",
    y="tip",
    hue="time",
    style="time",
    palette="colorblind",
    s=70,
    alpha=0.85,
    ax=axes[1, 0],
)
axes[1, 0].set(
    title="Bigger bills strongly lead to bigger tips at both lunch and dinner",
    xlabel="Total bill (USD)",
    ylabel="Tip amount (USD)",
)
axes[1, 0].legend(title="Meal time", frameon=True)
axes[1, 0].text(
    0.5, -0.22,
    "Takeaway: There is a clear positive linear trend between total bill and tip across both meal times.",
    transform=axes[1, 0].transAxes,
    ha="center", va="top", fontsize=8.5, style="italic", color="#444444",
)

# Chart 4: Correlation Heatmap — Which numbers move together?
sns.heatmap(
    corr_matrix,
    annot=True,
    fmt=".2f",
    cmap="Blues",
    vmin=-1,
    vmax=1,
    square=True,
    linewidths=0.5,
    cbar_kws={"label": "Correlation coefficient (r)"},
    ax=axes[1, 1],
)
axes[1, 1].set_title("Total bill and tip share the strongest positive correlation (r = 0.68)")
axes[1, 1].text(
    0.5, -0.22,
    "Takeaway: Total bill correlates strongest with tip (0.68), followed by total bill and party size (0.60).",
    transform=axes[1, 1].transAxes,
    ha="center", va="top", fontsize=8.5, style="italic", color="#444444",
)

# Adjust spacing so titles, labels, and takeaways do not overlap
plt.tight_layout(rect=[0, 0.04, 1, 0.94], h_pad=3.2)
plt.savefig("tips_dashboard.png", dpi=150)
print("Dashboard saved as 'tips_dashboard.png'.")
