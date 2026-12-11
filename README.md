# Formula 1 Race Strategy Analyzer

Formula One is decided by fractions of a second and pit-wall calls. This project combines real championship standings with simulated lap and pit-stop data to compare teams, circuits and race strategies.

**Live case study:** https://jayd409.github.io/projects/f1-race-strategy-analyzer/

## Business question
How dominant were the 2021-2023 champions, and how do pace and pit strategy compare across teams?

## Approach
- Uses the real final top-10 drivers' and top-5 constructors' standings for 2021-2023.
- Simulates lap times and pit stops for the first ten circuits of each season and the top five drivers.
- Uses SQL for standings, constructor points, average lap time, strategy mix and fastest team per circuit.

## Key results
- Real standings: Max Verstappen won all three titles; his 2023 margin was 290 points (575 to 285).
- Red Bull scored 860 constructors' points in 2023.
- Simulated pit stops: 2-stop was the most common strategy (73 driver-races).

## Data
Championship standings are the real final results. Lap times and pit stops are simulated, so pace and strategy results illustrate the analysis rather than describe real races.

## How to run
Requires Python 3.9 or newer.

```bash
git clone https://github.com/jayd409/f1-race-strategy-analyzer.git
cd f1-race-strategy-analyzer
pip install -r requirements.txt
python main.py
```

Then open `outputs/f1_dashboard.html` in a browser.

## Outputs
- `outputs/f1_dashboard.html`
- `outputs/data.db` (SQLite database)

## Project structure
```
.gitignore
main.py
requirements.txt
src/charts.py
src/data_generator.py
src/utils.py
```

## Tech stack
Python, pandas, SQLite, Matplotlib

## Author
Jay Desai · [desai.p.jay@gmail.com](mailto:desai.p.jay@gmail.com) · [Portfolio](https://jayd409.github.io) · [GitHub](https://github.com/jayd409)
