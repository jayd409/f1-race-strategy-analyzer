"""
Realistic F1 race data generator for 2021-2023 seasons.
Covers lap times, pit stop strategies, constructor standings, driver points.
"""
import random
import sqlite3
import pandas as pd

random.seed(7)

SEASONS = [2021, 2022, 2023]

DRIVERS = {
    2021: [
        ("Max Verstappen",    "Red Bull",    395),
        ("Lewis Hamilton",    "Mercedes",    387),
        ("Valtteri Bottas",   "Mercedes",    226),
        ("Sergio Perez",      "Red Bull",    190),
        ("Carlos Sainz",      "Ferrari",     164),
        ("Lando Norris",      "McLaren",     160),
        ("Charles Leclerc",   "Ferrari",     159),
        ("Daniel Ricciardo",  "McLaren",     115),
        ("Fernando Alonso",   "Alpine",       81),
        ("Esteban Ocon",      "Alpine",       74),
    ],
    2022: [
        ("Max Verstappen",    "Red Bull",    454),
        ("Charles Leclerc",   "Ferrari",     308),
        ("Sergio Perez",      "Red Bull",    305),
        ("George Russell",    "Mercedes",    275),
        ("Carlos Sainz",      "Ferrari",     246),
        ("Lewis Hamilton",    "Mercedes",    240),
        ("Lando Norris",      "McLaren",     122),
        ("Esteban Ocon",      "Alpine",       92),
        ("Sebastian Vettel",  "Aston Martin", 37),
        ("Lance Stroll",      "Aston Martin", 18),
    ],
    2023: [
        ("Max Verstappen",    "Red Bull",    575),
        ("Sergio Perez",      "Red Bull",    285),
        ("Fernando Alonso",   "Aston Martin",206),
        ("Lewis Hamilton",    "Mercedes",    234),
        ("Carlos Sainz",      "Ferrari",     200),
        ("Charles Leclerc",   "Ferrari",     206),
        ("Lando Norris",      "McLaren",     205),
        ("Oscar Piastri",     "McLaren",     97),
        ("George Russell",    "Mercedes",    175),
        ("Lance Stroll",      "Aston Martin",74),
    ],
}

# Key circuits per season (real race names)
CIRCUITS = {
    2021: ["Bahrain", "Emilia Romagna", "Spain", "Monaco", "Azerbaijan",
           "France", "Austria", "Britain", "Hungary", "Belgium",
           "Netherlands", "Italy", "Russia", "Turkey", "USA",
           "Mexico", "Brazil", "Qatar", "Saudi Arabia", "Abu Dhabi"],
    2022: ["Bahrain", "Saudi Arabia", "Australia", "Emilia Romagna", "Miami",
           "Spain", "Monaco", "Azerbaijan", "Canada", "Britain",
           "Austria", "France", "Hungary", "Belgium", "Netherlands",
           "Italy", "Singapore", "Japan", "USA", "Abu Dhabi"],
    2023: ["Bahrain", "Saudi Arabia", "Australia", "Azerbaijan", "Miami",
           "Monaco", "Spain", "Canada", "Austria", "Britain",
           "Hungary", "Belgium", "Netherlands", "Italy", "Singapore",
           "Japan", "Qatar", "USA", "Mexico", "Abu Dhabi"],
}

STRATEGIES = ["1-Stop", "2-Stop", "3-Stop", "Undercut", "Overcut"]
TYRE_COMPOUNDS = ["Soft", "Medium", "Hard"]


def generate_lap_times():
    rows = []
    lap_id = 1
    for season in SEASONS:
        for circuit in CIRCUITS[season][:10]:   # top 10 circuits per season
            drivers = DRIVERS[season][:5]
            base_lap = round(random.uniform(78, 105), 3)  # seconds
            for driver, constructor, _ in drivers:
                tier_offset = drivers.index((driver, constructor, _)) * 0.3
                for lap in range(1, 21):   # 20 sample laps per race
                    lt = base_lap + tier_offset + random.uniform(-0.8, 0.8)
                    if lap == 1:
                        lt += random.uniform(1, 4)   # formation/safety traffic
                    rows.append({
                        "lap_id":       lap_id,
                        "season":       season,
                        "circuit":      circuit,
                        "driver":       driver,
                        "constructor":  constructor,
                        "lap":          lap,
                        "lap_time_sec": round(lt, 3),
                    })
                    lap_id += 1
    return pd.DataFrame(rows)


def generate_pit_stops():
    rows = []
    pit_id = 1
    for season in SEASONS:
        for circuit in CIRCUITS[season][:10]:
            drivers = DRIVERS[season][:5]
            for driver, constructor, _ in drivers:
                stops = random.choices([1, 2, 3], weights=[40, 45, 15])[0]
                strategy = STRATEGIES[stops - 1] if stops <= 3 else "3-Stop"
                for s in range(1, stops + 1):
                    lap = random.randint(15 * s, 25 * s)
                    rows.append({
                        "pit_id":          pit_id,
                        "season":          season,
                        "circuit":         circuit,
                        "driver":          driver,
                        "stop_number":     s,
                        "lap":             lap,
                        "pit_duration_sec":round(random.uniform(2.2, 4.8), 2),
                        "tyre_fitted":     random.choice(TYRE_COMPOUNDS),
                        "strategy":        strategy,
                    })
                    pit_id += 1
    return pd.DataFrame(rows)


def generate_constructors():
    rows = []
    for season in SEASONS:
        points = {
            2021: [("Mercedes", 613), ("Red Bull", 585), ("Ferrari", 323),
                   ("McLaren", 275), ("Alpine", 155)],
            2022: [("Red Bull", 759), ("Ferrari", 554), ("Mercedes", 515),
                   ("Alpine", 173), ("McLaren", 159)],
            2023: [("Red Bull", 860), ("Mercedes", 409), ("Ferrari", 406),
                   ("McLaren", 302), ("Aston Martin", 280)],
        }
        for rank, (team, pts) in enumerate(points[season], 1):
            rows.append({"season": season, "constructor": team,
                         "points": pts, "championship_rank": rank})
    return pd.DataFrame(rows)


def generate_driver_standings():
    rows = []
    for season in SEASONS:
        for rank, (driver, constructor, pts) in enumerate(DRIVERS[season], 1):
            rows.append({"season": season, "driver": driver,
                         "constructor": constructor, "points": pts,
                         "championship_rank": rank})
    return pd.DataFrame(rows)


def save_to_db(lap_df, pit_df, con_df, drv_df, db_path="outputs/data.db"):
    conn = sqlite3.connect(db_path)
    lap_df.to_sql("lap_times",          conn, if_exists="replace", index=False)
    pit_df.to_sql("pit_stops",          conn, if_exists="replace", index=False)
    con_df.to_sql("constructor_standings", conn, if_exists="replace", index=False)
    drv_df.to_sql("driver_standings",   conn, if_exists="replace", index=False)
    conn.commit()
    conn.close()


def query(sql, db_path="outputs/data.db"):
    conn = sqlite3.connect(db_path)
    df = pd.read_sql_query(sql, conn)
    conn.close()
    return df
