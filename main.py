import sys, os
sys.path.insert(0, 'src')
os.makedirs('outputs', exist_ok=True)

from data_generator import (generate_lap_times, generate_pit_stops,
                             generate_constructors, generate_driver_standings,
                             save_to_db, query)

print("=" * 55)
print("  Formula 1 Race Strategy Analyzer (2021–2023)")
print("=" * 55)

laps     = generate_lap_times()
pits     = generate_pit_stops()
constr   = generate_constructors()
drivers  = generate_driver_standings()

save_to_db(laps, pits, constr, drivers)

print(f"\n  Lap time records   : {len(laps)}")
print(f"  Pit stop records   : {len(pits)}")
print(f"  Constructor records: {len(constr)}")
print(f"  Driver standings   : {len(drivers)}")

# ── Driver Championship Standings by Season
print("\n--- Championship Standings (Top 5 per Season) ---")
r1 = query("""
    SELECT season, driver, constructor, points, championship_rank
    FROM driver_standings
    WHERE championship_rank <= 5
    ORDER BY season, championship_rank
""")
print(r1.to_string(index=False))

# ── Constructor Points Progression
print("\n--- Constructor Points by Season ---")
r2 = query("""
    SELECT season, constructor, points, championship_rank
    FROM constructor_standings
    ORDER BY season, championship_rank
""")
print(r2.to_string(index=False))

# ── Average Lap Time by Constructor (2023)
print("\n--- Average Lap Time by Constructor (2023) ---")
r3 = query("""
    SELECT constructor,
           ROUND(AVG(lap_time_sec), 3) AS avg_lap_sec,
           COUNT(*) AS laps_recorded
    FROM lap_times
    WHERE season = 2023
    GROUP BY constructor
    ORDER BY avg_lap_sec
""")
print(r3.to_string(index=False))

# ── Pit Stop Strategy Distribution
print("\n--- Pit Stop Strategy Distribution (all seasons) ---")
r4 = query("""
    SELECT strategy,
           COUNT(DISTINCT driver || circuit || season) AS races,
           ROUND(AVG(pit_duration_sec), 2)             AS avg_stop_sec
    FROM pit_stops
    GROUP BY strategy
    ORDER BY races DESC
""")
print(r4.to_string(index=False))

# ── Fastest average lap per circuit (2023)
print("\n--- Fastest Constructor per Circuit (2023, avg lap time) ---")
r5 = query("""
    SELECT circuit, constructor,
           ROUND(MIN(avg_lap), 3) AS best_avg_lap_sec
    FROM (
        SELECT circuit, constructor,
               AVG(lap_time_sec) AS avg_lap
        FROM lap_times
        WHERE season = 2023
        GROUP BY circuit, constructor
    )
    GROUP BY circuit
    ORDER BY circuit
""")
print(r5.to_string(index=False))

print("\n✓  Analysis complete. Database saved to outputs/data.db")
