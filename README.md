# Project 02: Data Visualization with Matplotlib & Seaborn

An exploratory data visualization project using **Python**, **Matplotlib**, and **Seaborn** on the built-in `tips` dataset.

## Guiding Questions & Charts
1. **How are total bills distributed?** — Histogram with KDE curve
2. **Do tips differ by day of the week?** — Box plot ordered from Thursday to Sunday
3. **Does a bigger bill mean a bigger tip?** — Scatter plot coloured by meal time (`Lunch` vs `Dinner`)
4. **Which numeric variables move together?** — Annotated correlation heatmap

## Key Takeaways
- **Bill Distribution:** Total bills are right-skewed, with the majority clustered between $10 and $25.
- **Tips by Day:** Saturday and Sunday show higher upper-range tips and larger outliers than weekdays.
- **Bill vs. Tip:** There is a clear positive linear trend between total bill and tip across both lunch and dinner.
- **Correlations:** `total_bill` and `tip` have the strongest positive correlation (`r = 0.68`), followed by `total_bill` and `size` (`r = 0.60`).

## Formatting & Accessibility
- Uses Seaborn's `colorblind` palette consistently across charts (avoiding red/green pairings).
- Every chart includes a finding-driven title, labelled axes with units (USD), and a one-line takeaway underneath.
- Combined into a clean 2x2 grid (`tips_dashboard.png`) saved at `150 dpi`.

## How to Run
1. Install dependencies:
   ```bash
   pip install matplotlib seaborn pandas
   ```
2. Run the script:
   ```bash
   python tips_visualization.py
   ```
