# ML Foundations Capstone Report

**Student:** Safar Alshamrani

## 1) Introduction
I used a used-vehicles dataset taken from the uploaded `vehicles.csv` file. To keep the project simple and runnable, I worked on a sample of 20,000 listings from that file. The target column is `price`. The main questions were: what makes a used-car listing more expensive, which fields need cleaning before analysis, and which new features can make the vehicle data easier to study.

## 2) Cleaning Summary
The raw file had mixed data types, missing values, text-heavy columns, and a very skewed target. I removed columns that do not help this structured pipeline, such as URLs, long text, image links, and fully missing fields. I converted `posting_date` to datetime and built `cylinders_num` from the original text column. Missing numeric values in `year`, `odometer`, `lat`, `long`, and `cylinders_num` were filled with the median. Missing values in the selected categorical columns were filled with `Missing`. I also removed duplicate rows and capped `price` at the 99th percentile. This kept the main market range while reducing the effect of extreme listings.

## 3) Feature Engineering Summary
I created one ordered feature and several simple derived features that match the course tasks. First, I ordinal-encoded `condition` so the values follow a meaningful order from weak condition to strong condition. Then I created `vehicle_age`, `price_per_mile`, and `miles_per_year`. These features connect price, age, and mileage in a more useful way than the raw fields alone. I also added `condition_x_vehicle_age` as an interaction feature. For transformation, I used `np.log1p()` on `odometer` to reduce skewness. I binned `vehicle_age` into four groups: New, Recent, Used, and Old. Finally, I one-hot encoded `fuel` and `transmission`, then removed highly correlated numeric features when the absolute correlation was above 0.95.

## 4) Key Findings
The first important finding is that price is strongly right-skewed even after cleaning, but the upper tail becomes much more stable after 99th-percentile capping. The second finding is that fuel type and vehicle type clearly separate price levels. In the grouped summaries, pickup vehicles had the highest mean price, while mini-vans had the lowest mean price. The third finding is that vehicle age and mileage remain the strongest numeric factors. The correlation heatmap showed that price has its strongest linear relationship with age- and year-related features, while the scatter plot showed a general decline in price as odometer increases.

My best chart is the **Price by Type** boxplot. It gives a clear view of how the vehicle market is split into lower-price and higher-price groups.

![Best chart](report_assets/price_by_type_boxplot.png)

## 5) What I would do next
If I had more time, I would test a larger sample from the same uploaded file and compare the results with this sample. I would also study manufacturer-level price patterns in more detail and try a small prediction model after the analysis stage to check which engineered features matter the most.