import matplotlib.pyplot as plt
import numpy as np
from utils import make_html

TEAM_COLORS = {'Red Bull': '#1E41FF', 'Mercedes': '#00A19C', 'Ferrari': '#DC0000',
               'McLaren': '#FF8700', 'Alpine': '#0090FF', 'Aston Martin': '#006F62',
               'AlphaTauri': '#2B4562', 'Alfa Romeo': '#900000'}


def build_dashboard(drivers, constructors, laps, pits):
    charts = []
    seasons = sorted(drivers['season'].unique())

    # 1. Champion vs runner-up points (real)
    fig, ax = plt.subplots(figsize=(8, 4.5))
    top2 = drivers[drivers['championship_rank'] <= 2].pivot(index='season', columns='championship_rank', values='points')
    x = np.arange(len(seasons)); w = 0.38
    ax.bar(x - w / 2, top2[1], w, color='#1E41FF', label='Champion')
    ax.bar(x + w / 2, top2[2], w, color='#9CA3AF', label='Runner-up')
    for i, s in enumerate(seasons):
        gap = top2.loc[s, 1] - top2.loc[s, 2]
        ax.text(i, top2.loc[s, 1] + 10, f'+{gap:g}', ha='center', fontweight='bold')
    ax.set_xticks(x); ax.set_xticklabels(seasons)
    ax.set_ylabel('Points'); ax.set_ylim(0, top2.values.max() * 1.15)
    ax.legend(); ax.set_title("Drivers' Title Margin (real standings)")
    charts.append(("Drivers' Title Margin", fig))

    # 2. Constructor points by season (real)
    fig, ax = plt.subplots(figsize=(8, 4.5))
    piv = constructors.pivot(index='season', columns='constructor', values='points').fillna(0)
    for team in piv.columns:
        ax.plot(piv.index, piv[team], marker='o', linewidth=2, color=TEAM_COLORS.get(team, '#666'), label=team)
    ax.set_xticks(seasons); ax.set_ylabel('Points')
    ax.legend(fontsize=8, ncol=2); ax.set_title("Constructors' Points, Top 5 (real standings)")
    charts.append(("Constructors' Points", fig))

    # 3. Share of top-10 points by team (real)
    fig, ax = plt.subplots(figsize=(8, 4.5))
    share = drivers.groupby(['season', 'constructor'])['points'].sum().unstack(fill_value=0)
    share = share.div(share.sum(axis=1), axis=0) * 100
    bottom = np.zeros(len(share))
    for team in share.columns[share.max().argsort()[::-1]]:
        ax.bar(share.index.astype(str), share[team], bottom=bottom, color=TEAM_COLORS.get(team, '#666'), label=team)
        bottom += share[team].values
    ax.set_ylabel('% of points scored by the top 10 drivers')
    ax.legend(fontsize=7, ncol=2, loc='upper left', bbox_to_anchor=(1, 1))
    ax.set_title('Points Share by Team (real standings)')
    charts.append(('Points Share by Team', fig))

    # 4. Simulated average lap time by constructor, latest season
    last = laps[laps['season'] == seasons[-1]]
    avg = last.groupby('constructor')['lap_time_sec'].mean().sort_values()
    fig, ax = plt.subplots(figsize=(8, 4.5))
    ax.barh(avg.index, avg.values - avg.min(), color=[TEAM_COLORS.get(t, '#666') for t in avg.index])
    ax.invert_yaxis()
    ax.set_xlabel('Seconds slower per lap than the fastest team')
    ax.set_title(f'Average Lap Deficit, {seasons[-1]} (simulated laps)')
    charts.append(('Lap Time Deficit', fig))

    # 5. Simulated pit strategy mix
    races = pits.drop_duplicates(['season', 'circuit', 'driver'])
    mix = races.groupby(['season', 'strategy']).size().unstack(fill_value=0)
    fig, ax = plt.subplots(figsize=(8, 4.5))
    mix.plot(kind='bar', ax=ax, color=['#10B981', '#F59E0B', '#EF4444'], rot=0)
    ax.set_ylabel('Driver-races'); ax.set_xlabel('')
    ax.set_title('Pit Strategy Mix (simulated pit stops)')
    charts.append(('Pit Strategy Mix', fig))

    # 6. Simulated pit-stop duration distribution
    fig, ax = plt.subplots(figsize=(8, 4.5))
    ax.hist(pits['pit_duration_sec'], bins=20, color='#6366F1', edgecolor='white')
    ax.axvline(pits['pit_duration_sec'].median(), color='#111', linestyle='--',
               label=f"Median {pits['pit_duration_sec'].median():.2f}s")
    ax.set_xlabel('Stationary time (s)'); ax.set_ylabel('Pit stops'); ax.legend()
    ax.set_title('Pit Stop Durations (simulated)')
    charts.append(('Pit Stop Durations', fig))

    champs = drivers[drivers['championship_rank'] == 1]
    margin = (top2[1] - top2[2])
    kpis = [
        ('Seasons', f'{len(seasons)}'),
        ("Drivers' Champion", f"{champs['driver'].mode()[0]} ({(champs['driver'] == champs['driver'].mode()[0]).sum()}x)"),
        ('Biggest Title Margin', f"{margin.max():g} pts ({margin.idxmax()})"),
        ('Simulated Pit Stops', f'{len(pits)}'),
    ]
    with open('outputs/f1_dashboard.html', 'w') as f:
        f.write(make_html(charts, 'Formula 1 Race Strategy Analyzer, 2021-2023', kpis))
