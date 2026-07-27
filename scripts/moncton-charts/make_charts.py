import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from matplotlib import font_manager as fm
import matplotlib.patheffects as pe

OUT = "../../output/landing-pages/moncton-drug-crisis/assets/"

# Brand palette
INK   = "#1f2d3d"   # deep ink
TEAL  = "#2a6f77"   # calm teal
GOLD  = "#d98a29"   # saffron/gold accent
RED   = "#b5482f"   # muted alarm
GREY  = "#8a93a0"
BG    = "#ffffff"
SOFT  = "#f3efe8"

plt.rcParams.update({
    "font.family": "DejaVu Sans",
    "axes.edgecolor": "#d8d2c7",
    "axes.linewidth": 1,
    "text.color": INK,
    "axes.labelcolor": INK,
    "xtick.color": INK,
    "ytick.color": INK,
})

def save(fig, name):
    fig.savefig(OUT+name, dpi=190, bbox_inches="tight", facecolor=BG)
    plt.close(fig)
    print("saved", name)

# ---------- Chart 1: Scale of the 2026 surge ----------
fig, ax = plt.subplots(figsize=(8.6,4.6))
labels = ["Ambulance N.B.\nsuspected overdose calls\n(May 29 – June 11)",
          "Harvest House Atlantic\noverdose responses\n(June 1 – June 11)",
          "YMCA of Greater Moncton\noverdose responses\n(since May 29)"]
vals = [248, 309, 75]
colors = [TEAL, RED, GOLD]
bars = ax.barh(labels, vals, color=colors, height=0.62, zorder=3)
ax.invert_yaxis()
ax.set_xlim(0, 360)
for b,v in zip(bars, vals):
    txt = f"{v}+" if v==75 else f"{v}"
    ax.text(v+6, b.get_y()+b.get_height()/2, txt, va="center", ha="left",
            fontsize=17, fontweight="bold", color=INK)
ax.set_title("Greater Moncton's overdose surge, in two weeks", fontsize=15.5,
             fontweight="bold", loc="left", pad=12)
ax.set_xlabel("Number of overdose responses reported", fontsize=10.5)
ax.grid(axis="x", color="#e7e2d8", zorder=0)
ax.tick_params(axis="y", length=0, labelsize=9.4)
for s in ["top","right"]: ax.spines[s].set_visible(False)
fig.text(0.01,-0.02,"Sources: Ambulance N.B.; Harvest House Atlantic; YMCA of Greater Moncton, via CBC News & CTV News Atlantic (June 2026).",
         fontsize=7.6, color=GREY)
save(fig,"chart1_surge.png")

# ---------- Chart 2: Fentanyl involvement rising ----------
fig, ax = plt.subplots(figsize=(8.6,4.6))
yrs = ["2022","2023","2024"]
pct = [40,56,57]
bars = ax.bar(yrs, pct, color=[GREY,GOLD,RED], width=0.56, zorder=3)
ax.set_ylim(0,70)
for b,p in zip(bars,pct):
    ax.text(b.get_x()+b.get_width()/2, p+1.6, f"{p}%", ha="center",
            fontsize=16, fontweight="bold", color=INK)
ax.set_title("Share of N.B. opioid-related deaths involving fentanyl",
             fontsize=15.5, fontweight="bold", loc="left", pad=12)
ax.set_ylabel("% of opioid-related deaths", fontsize=10.5)
ax.grid(axis="y", color="#e7e2d8", zorder=0)
ax.tick_params(length=0, labelsize=12)
for s in ["top","right"]: ax.spines[s].set_visible(False)
ax.annotate("72 deaths in 2023  •  78 deaths in 2024\nboth record years for fentanyl involvement",
            xy=(0.5,0.86), xycoords="axes fraction", ha="center", fontsize=9.6,
            color=INK, bbox=dict(boxstyle="round,pad=0.5", fc=SOFT, ec="#e1dccf"))
fig.text(0.01,-0.02,"Source: New Brunswick Public Health, opioid-related harm surveillance report, via CBC News (2024 & 2025).",
         fontsize=7.6, color=GREY)
save(fig,"chart2_fentanyl.png")

# ---------- Chart 3: Naloxone distribution ----------
fig, ax = plt.subplots(figsize=(8.6,4.6))
yrs = ["2020","2021","2022","2023","2024"]
vals = [146,634,2500,2500,4215]
colors=[GREY,GREY,TEAL,TEAL,RED]
bars = ax.bar(yrs, vals, color=colors, width=0.6, zorder=3)
ax.set_ylim(0,4900)
labelstr=["146","634","2,000–3,000*","2,000–3,000*","4,215"]
for b,v,ls in zip(bars,vals,labelstr):
    ax.text(b.get_x()+b.get_width()/2, v+90, ls, ha="center",
            fontsize=11, fontweight="bold", color=INK)
ax.set_title("Take-home naloxone kits distributed in New Brunswick",
             fontsize=15.5, fontweight="bold", loc="left", pad=12)
ax.set_ylabel("Kits distributed per year", fontsize=10.5)
ax.grid(axis="y", color="#e7e2d8", zorder=0)
ax.tick_params(length=0, labelsize=12)
for s in ["top","right"]: ax.spines[s].set_visible(False)
fig.text(0.01,-0.04,"*2022 & 2023 reported as a 2,000–3,000 range. Source: N.B. Public Health, via CBC News (June 2025).",
         fontsize=7.6, color=GREY)
save(fig,"chart3_naloxone.png")
print("done")
