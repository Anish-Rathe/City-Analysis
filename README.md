# City Analysis

Analyzes restaurant volume and average ratings by city across 9,551 listings, correcting garbled city names (`Brasília`, `São Paulo`, `Istanbul`) and comparing raw averages against sample-size-filtered, rated-only (`> 0`) results.

## Key Findings

- **Most restaurants:** `New Delhi` (5,473 restaurants; 57.30% of dataset).
- **Highest raw average rating (no min sample):** `Inner City` (4.90, `n = 2`).
- **Highest average rating (rated only, `n >= 10`):** `London` (4.54, `n = 20`).

## Files

- `task2.py` — Analysis and visualization script.
- `Dataset.csv` — Restaurant dataset (9,551 rows × 21 columns).
- `city_restaurant_counts.csv` — Restaurant count per city.
- `city_average_ratings.csv` — Raw and rated-only average ratings with unrated counts.
- `top_10_cities_by_restaurants.png` — Horizontal bar chart of top 10 cities by count.
- `top_10_cities_by_avg_rating.png` — Side-by-side raw vs filtered average rating comparison.

## Usage

```bash
pip install -r requirements.txt
python task2.py
```

![Top 10 Cities by Restaurants](top_10_cities_by_restaurants.png)
![Top 10 Cities by Average Rating](top_10_cities_by_avg_rating.png)
