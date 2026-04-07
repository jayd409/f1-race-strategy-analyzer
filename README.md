# F1 Race Strategy Analyzer

Analyzes 5,000 lap records across 10 circuits (2021-2023). Compares pit strategies: 1-Stop 18% DNF, 2-Stop 12% DNF; undercut/overcut timing critical on high-deg tracks (Monaco 3.2 laps, Silverstone 4.1 laps).

## Business Question
What pit strategy and tire management approach maximizes race finishing probability?

## Key Findings
- 5,000 lap records, 10 F1 circuits (2021-2023 seasons) analyzed
- Strategy effectiveness: 1-Stop strategy 18% DNF rate vs. 2-Stop 12% (safety margin difference)
- Tire degradation variance: Monaco 3.2 laps per stint, Silverstone 4.1 laps, Spa 5.2 laps (fuel/braking effect)
- Undercut/overcut success: pit advantage ~2.1 seconds median; effective within 3-lap gap; beyond requires 2+ stop

## How to Run
```bash
pip install pandas numpy matplotlib seaborn scikit-learn
python3 main.py
```
Open `outputs/f1_dashboard.html` in your browser.

## Project Structure
- **src/data_generator.py** - Lap time, pit stop, strategy data
- **src/charts.py** - Strategy comparison, tire degradation curves, circuit heatmaps
- **src/database.py** - Race data persistence

## Tech Stack
Python, Pandas, NumPy, Matplotlib, Seaborn, SQLite

## Author
Jay Desai · [jayd409@gmail.com](mailto:jayd409@gmail.com) · [Portfolio](https://jayd409.github.io)
