from pathlib import Path

import matplotlib.pyplot as plt
import pandas as pd

BASE_DIR = Path(__file__).resolve().parent
DATASET_PATH = BASE_DIR / "Dataset.csv"

CITY_NAME_FIXES = {
    "Bras\ufffd_lia": "Brasília",
    "S\ufffd\ufffdo Paulo": "São Paulo",
    "\ufffd\ufffdstanbul": "Istanbul",
}


def main() -> None:
    df = pd.read_csv(DATASET_PATH, encoding="utf-8-sig")
    df = df.dropna(subset=["City", "Aggregate rating"]).copy()
    df["City"] = df["City"].replace(CITY_NAME_FIXES)

    # Restaurant counts per city
    city_counts = df["City"].value_counts().rename_axis("City").reset_index(name="Count")
    top_city_row = city_counts.iloc[0]
    print(f"City with the most restaurants: {top_city_row['City']} ({top_city_row['Count']:,} restaurants)")
    city_counts.to_csv(BASE_DIR / "city_restaurant_counts.csv", index=False, encoding="utf-8")

    # Average ratings per city (all rows vs rated-only, including sample size)
    rated_df = df[df["Aggregate rating"] > 0]
    city_all = (
        df.groupby("City")["Aggregate rating"]
        .agg(
            **{
                "Restaurant Count": "count",
                "Unrated Count": lambda s: int((s == 0).sum()),
                "Avg Rating (All)": "mean",
            }
        )
    )
    city_rated = rated_df.groupby("City")["Aggregate rating"].agg(
        **{
            "Rated Count": "count",
            "Avg Rating (Rated Only)": "mean",
        }
    )
    city_ratings = (
        city_all.join(city_rated, how="left")
        .fillna({"Rated Count": 0})
        .sort_values(by="Avg Rating (All)", ascending=False)
        .reset_index()
    )
    city_ratings["Rated Count"] = city_ratings["Rated Count"].astype(int)

    raw_top = city_ratings.iloc[0]
    filtered_top_df = (
        city_ratings[city_ratings["Rated Count"] >= 10]
        .sort_values(by="Avg Rating (Rated Only)", ascending=False)
    )
    filt_top = filtered_top_df.iloc[0]

    print(
        f"Highest average rating (all cities, no min count): "
        f"{raw_top['City']} ({raw_top['Avg Rating (All)']:.2f}, n={raw_top['Restaurant Count']})"
    )
    print(
        f"Highest average rating (rated only, n >= 10): "
        f"{filt_top['City']} ({filt_top['Avg Rating (Rated Only)']:.2f}, n={filt_top['Rated Count']})"
    )
    city_ratings.to_csv(BASE_DIR / "city_average_ratings.csv", index=False, encoding="utf-8")

    # Plot 1 - Top 10 Cities by Number of Restaurants (horizontal bar for legibility)
    top10_counts = city_counts.head(10).iloc[::-1]
    fig, ax = plt.subplots(figsize=(10, 6))
    bars = ax.barh(top10_counts["City"], top10_counts["Count"], color="steelblue")
    ax.set_title("Top 10 Cities by Number of Restaurants")
    ax.set_xlabel("Number of Restaurants")
    ax.set_ylabel("City")
    ax.set_xlim(0, top10_counts["Count"].max() * 1.16)
    ax.grid(axis="x", linestyle="--", alpha=0.6)

    for bar, cnt in zip(bars, top10_counts["Count"]):
        ax.text(
            bar.get_width() + top10_counts["Count"].max() * 0.012,
            bar.get_y() + bar.get_height() / 2,
            f"{cnt:,}",
            va="center",
            ha="left",
            fontsize=9,
        )

    fig.tight_layout()
    fig.savefig(BASE_DIR / "top_10_cities_by_restaurants.png", dpi=150, bbox_inches="tight")
    plt.close(fig)

    # Plot 2 - Top 10 Cities by Average Rating (All vs Filtered n >= 10 rated-only)
    raw_top10 = city_ratings.head(10).iloc[::-1]
    filt_top10 = filtered_top_df.head(10).iloc[::-1]

    fig, axes = plt.subplots(1, 2, figsize=(14, 6), sharex=True)

    raw_labels = [f"{c} (n={n})" for c, n in zip(raw_top10["City"], raw_top10["Restaurant Count"])]
    bars_l = axes[0].barh(raw_labels, raw_top10["Avg Rating (All)"], color="mediumseagreen")
    axes[0].set_title("Top 10 Cities by Avg Rating\n(All Restaurants, No Min Sample)")
    axes[0].set_xlabel("Average Rating")
    axes[0].set_xlim(0, 5.6)
    axes[0].grid(axis="x", linestyle="--", alpha=0.6)
    for bar, val in zip(bars_l, raw_top10["Avg Rating (All)"]):
        axes[0].text(val + 0.06, bar.get_y() + bar.get_height() / 2, f"{val:.2f}", va="center", fontsize=9)

    filt_labels = [f"{c} (n={n})" for c, n in zip(filt_top10["City"], filt_top10["Rated Count"])]
    bars_r = axes[1].barh(filt_labels, filt_top10["Avg Rating (Rated Only)"], color="teal")
    axes[1].set_title("Top 10 Cities by Avg Rating\n(Rated Only > 0, Min 10 Restaurants)")
    axes[1].set_xlabel("Average Rating")
    axes[1].grid(axis="x", linestyle="--", alpha=0.6)
    for bar, val in zip(bars_r, filt_top10["Avg Rating (Rated Only)"]):
        axes[1].text(val + 0.06, bar.get_y() + bar.get_height() / 2, f"{val:.2f}", va="center", fontsize=9)

    fig.tight_layout()
    fig.savefig(BASE_DIR / "top_10_cities_by_avg_rating.png", dpi=150, bbox_inches="tight")
    plt.close(fig)


if __name__ == "__main__":
    main()
