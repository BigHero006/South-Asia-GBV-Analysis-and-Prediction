import numpy as np
import pandas as pd
import streamlit as st
import matplotlib.pyplot as plt
import matplotlib.ticker as mticker
import seaborn as sns
import squarify
from pathlib import Path

try:
    import plotly.express as px
    PLOTLY_AVAILABLE = True
except ImportError:
    PLOTLY_AVAILABLE = False

try:
    from statsmodels.tsa.holtwinters import ExponentialSmoothing
    HW_AVAILABLE = True
except ImportError:
    HW_AVAILABLE = False


st.set_page_config(
    page_title="GBV in South Asia Dashboard",
    page_icon="GBV",
    layout="wide",
    initial_sidebar_state="expanded",
)

PRIMARY_TEXT = "#000000"
SUBTLE_TEXT = "#000000"
GRID_COLOR = "#D8E1EB"

CB_BLUE, CB_ORANGE, CB_PURPLE = "#648FFF", "#FE6100", "#785EF0"
CB_YELLOW, CB_TEAL, CB_PINK = "#FFB000", "#009E73", "#DC267F"
CB_RED = "#D32F2F"
CB_CAT = [CB_BLUE, CB_ORANGE, CB_PURPLE, CB_YELLOW, CB_TEAL, CB_PINK, "#994F00", "#006CD1", "#E40479"]

COUNTRY_COLORS = {
    "India": CB_BLUE,
    "Pakistan": CB_ORANGE,
    "Bangladesh": CB_PURPLE,
    "Nepal": CB_YELLOW,
    "Sri Lanka": CB_TEAL,
    "Afghanistan": CB_PINK,
    "Maldives": "#994F00",
    "Bhutan": "#006CD1",
}
COUNTRY_ORDER = ["India", "Pakistan", "Bangladesh", "Nepal", "Sri Lanka", "Afghanistan", "Maldives", "Bhutan"]
DEMO_COLORS = {
    "Woman": CB_PINK,
    "Girl-Child": CB_PURPLE,
    "Boy-Child": CB_TEAL,
    "Man": CB_BLUE,
}

BG_FIG, BG_AX = "#F7F7F7", "#FFFFFF"
TEXT_C = "#000000"
SPINE_C = "#BBBBBB"
CHART_H = 3.8
CHART_W = 7.0
ROW1_WIDTHS = [1.6, 1.6, 1.6]
ROW2_WIDTHS = [1.6, 1.6, 1.6]

plt.rcParams.update(
    {
        "figure.facecolor": BG_FIG,
        "axes.facecolor": BG_AX,
        "axes.spines.top": False,
        "axes.spines.right": False,
        "axes.edgecolor": SPINE_C,
        "axes.labelcolor": TEXT_C,
        "axes.titlecolor": TEXT_C,
        "xtick.color": TEXT_C,
        "ytick.color": TEXT_C,
        "text.color": TEXT_C,
        "axes.grid": True,
        "axes.axisbelow": True,
        "grid.color": GRID_COLOR,
        "grid.linewidth": 0.6,
        "grid.linestyle": "--",
        "legend.facecolor": BG_FIG,
        "legend.edgecolor": SPINE_C,
        "legend.framealpha": 0.9,
        "font.family": "DejaVu Sans",
        "font.size": 10,
        "axes.titlesize": 13,
        "axes.labelsize": 10.5,
        "figure.dpi": 130,
    }
)
sns.set_theme(style="white", font_scale=1.0)


def _style_ax(ax, grid_axis="y"):
    ax.spines["top"].set_visible(False)
    ax.spines["right"].set_visible(False)
    ax.spines["left"].set_color("#B9BDC6")
    ax.spines["bottom"].set_color("#B9BDC6")
    ax.grid(True, axis=grid_axis, color="#D7DBE3", linewidth=0.6, linestyle="--", zorder=0)
    ax.set_axisbelow(True)


def _render_same_height(fig):
    fig.set_figheight(CHART_H)
    fig.set_figwidth(CHART_W)
    # Preserve suptitles on multi-axis charts while keeping consistent spacing.
    if getattr(fig, "_suptitle", None) is not None:
        fig.tight_layout(rect=[0, 0, 1, 0.95])
    else:
        fig.tight_layout()
    st.pyplot(fig, width="stretch")

# Visual system: restrained palette, strong hierarchy, and high data-ink ratio.
st.markdown(
    """
    <style>
    @import url('https://fonts.googleapis.com/css2?family=Libre+Baskerville:wght@700&family=Manrope:wght@400;600;700;800&display=swap');

    .stApp {
        background: #e7e9ed;
    }

    html, body, [class*="css"] {
        font-family: 'Manrope', sans-serif;
        color: #000000;
    }

    .block-container {
        max-width: 1320px;
        padding-top: 0.35rem;
        padding-bottom: 1.4rem;
    }

    header[data-testid="stHeader"] {
        background: transparent;
    }

    .title-strip {
        border: 1px solid #b8bcc4;
        background: #f3f4f6;
        text-align: center;
        font-family: 'Libre Baskerville', serif;
        font-size: 38px;
        font-weight: 700;
        padding: 0.35rem 0.5rem;
        margin-bottom: 0.5rem;
        color: #000000;
    }

    .section-head {
        margin-top: 0.2rem;
        margin-bottom: 0.25rem;
        font-family: 'Libre Baskerville', serif;
        font-size: 18px;
        font-weight: 700;
        color: #000000;
    }

    .panel-head {
        font-family: 'Libre Baskerville', serif;
        font-size: 15px;
        font-weight: 700;
        margin: 0.15rem 0 0.25rem 0;
        color: #000000;
    }

    [data-testid="stMetric"] {
        border: 1px solid #d0d4db;
        background: #f7f8fa;
        border-radius: 0;
        padding: 0.25rem 0.65rem;
        min-height: 84px;
    }

    [data-testid="stMetricLabel"] {
        color: #000000;
        font-size: 0.83rem;
        font-weight: 600;
    }

    [data-testid="stMetricValue"] {
        color: #000000;
        font-size: 1.8rem;
        font-weight: 800;
        line-height: 1.1;
    }

    label, .stSlider label, .stSelectbox label, .stMultiSelect label, .stTextInput label {
        color: #000000 !important;
    }

    .stCaption, .stMarkdown p, .stMarkdown div, .stAlert, .stInfo {
        color: #000000 !important;
    }

    div[data-baseweb="select"] > div,
    .stSlider > div {
        background: #f7f8fa;
        border: 1px solid #bcc0c8;
        border-radius: 0;
    }

    div[data-baseweb="select"] input,
    div[data-baseweb="select"] span,
    div[data-baseweb="select"] div {
        color: #000000 !important;
    }

    div[data-baseweb="select"] [role="option"] {
        color: #000000 !important;
    }

    [data-testid="stSidebar"] {
        background: linear-gradient(135deg, #f8f9fb 0%, #f0f2f7 100%);
        border-right: 2px solid #d8dce5;
        min-width: 290px !important;
    }

    [data-testid="stSidebar"] [data-testid="stVerticalBlock"] {
        gap: 1.5rem;
    }

    /* Keep sidebar controls accessible so users can always reveal the left panel. */
    [data-testid="collapsedControl"] {
        display: flex !important;
        visibility: visible !important;
        opacity: 1 !important;
        z-index: 9999 !important;
    }

    [data-testid="stSidebar"][aria-expanded="false"] {
        transform: translateX(0%) !important;
    }
    </style>
    """,
    unsafe_allow_html=True,
)


@st.cache_data
def load_data():
    data_dir = Path(__file__).resolve().parent / "Dataset"
    incidents = pd.read_csv(data_dir / "GBV_Incidents.csv")
    victims = pd.read_csv(data_dir / "GBV_Victims.csv")
    justice = pd.read_csv(data_dir / "GBV_Justice.csv")
    context = pd.read_csv(data_dir / "GBV_Context.csv")

    for df in [incidents, victims, justice, context]:
        if "Country" in df.columns:
            df["Country"] = df["Country"].astype(str).str.strip()
        if "Year" in df.columns:
            df["Year"] = pd.to_numeric(df["Year"], errors="coerce").astype("Int64")

    incidents["Cases_Reported"] = pd.to_numeric(
        incidents["Cases_Reported"], errors="coerce"
    ).fillna(0)
    victims["Victim_Count"] = pd.to_numeric(victims["Victim_Count"], errors="coerce").fillna(0)
    justice["Cases_Registered"] = pd.to_numeric(
        justice["Cases_Registered"], errors="coerce"
    ).fillna(0)
    justice["Cases_Resolved"] = pd.to_numeric(
        justice["Cases_Resolved"], errors="coerce"
    ).fillna(0)

    return incidents, victims, justice, context


incidents_df, victims_df, justice_df, context_df = load_data()

# Initialize filter defaults and options
all_years = sorted(incidents_df["Year"].dropna().astype(int).unique().tolist())
min_year = int(min(all_years)) if all_years else 2019
max_year = int(max(all_years)) if all_years else 2025
all_regions = sorted(incidents_df["Region"].dropna().astype(str).unique().tolist())
region_choice = ["(All)"] + all_regions
all_countries = sorted(incidents_df["Country"].dropna().astype(str).unique().tolist())
country_choice = ["(All)"] + all_countries

# Sidebar filters with enhanced styling
st.sidebar.markdown("<h3 style='color: #1a1a2e; font-size: 20px; margin-bottom: 1.5rem; text-align: center; border-bottom: 2px solid #648FFF; padding-bottom: 0.8rem;'> Filters </h3>", unsafe_allow_html=True)

st.sidebar.markdown("<p style='font-weight: 600; color: #1a1a2e; font-size: 12px; margin-bottom: 0.5rem; margin-top: 1rem;'> Year Range</p>", unsafe_allow_html=True)
selected_years = st.sidebar.slider("Year", min_value=min_year, max_value=max_year, value=(min_year, max_year), key="year_slider")

st.sidebar.markdown("<p style='font-weight: 600; color: #1a1a2e; font-size: 12px; margin-bottom: 0.5rem; margin-top: 1rem;'> Region</p>", unsafe_allow_html=True)
selected_region = st.sidebar.selectbox("Region", options=region_choice, index=0, key="region_select")

st.sidebar.markdown("<p style='font-weight: 600; color: #1a1a2e; font-size: 12px; margin-bottom: 0.5rem; margin-top: 1rem;'> Country</p>", unsafe_allow_html=True)
selected_country = st.sidebar.selectbox("Country", options=country_choice, index=0, key="country_select")

# Initial filter state (used for KPI calculation)
inc_filtered = incidents_df[incidents_df["Year"].between(selected_years[0], selected_years[1])].copy()
vic_filtered = victims_df[victims_df["Year"].between(selected_years[0], selected_years[1])].copy()
jus_filtered = justice_df[justice_df["Year"].between(selected_years[0], selected_years[1])].copy()

# Calculate KPI values
country_totals = (
    inc_filtered.groupby("Country", as_index=False)["Cases_Reported"].sum().sort_values(
        "Cases_Reported", ascending=False
    )
)

affected_country = "N/A"
affected_country_cases = 0
if not country_totals.empty:
    affected_country = str(country_totals.iloc[0]["Country"])
    affected_country_cases = int(country_totals.iloc[0]["Cases_Reported"])

total_reported = int(inc_filtered["Cases_Reported"].sum()) if not inc_filtered.empty else 0

overall_resolution_rate = 0.0
if not jus_filtered.empty and jus_filtered["Cases_Registered"].sum() > 0:
    overall_resolution_rate = (
        jus_filtered["Cases_Resolved"].sum() / jus_filtered["Cases_Registered"].sum()
    ) * 100

top_victim_group = "N/A"
if not vic_filtered.empty:
    grp = (
        vic_filtered.groupby("Victim_Demographic", as_index=False)["Victim_Count"]
        .sum()
        .sort_values("Victim_Count", ascending=False)
    )
    if not grp.empty:
        top_victim_group = str(grp.iloc[0]["Victim_Demographic"])

st.markdown("<div class='title-strip'>Gender-Based Violence in South Asia (2019-2025)</div>", unsafe_allow_html=True)

# Display KPI block
kpi1, kpi2, kpi3, kpi4 = st.columns([0.9, 1.0, 1.15, 1.25])
with kpi1:
    avg_cases = int(inc_filtered["Cases_Reported"].mean()) if not inc_filtered.empty else 0
    st.metric("Average Cases", f"{avg_cases:,}")
with kpi2:
    st.metric("Total Cases Reported", f"{total_reported:,}")
with kpi3:
    top_crime = "N/A"
    if not inc_filtered.empty:
        top_crime = (
            inc_filtered.groupby("Crime_Category")["Cases_Reported"]
            .sum()
            .sort_values(ascending=False)
            .index[0]
        )
    st.metric("Top Crime Category", top_crime)
with kpi4:
    st.metric("Most Affected Country", affected_country)

# Apply filters to datasets
inc_filtered = incidents_df[incidents_df["Year"].between(selected_years[0], selected_years[1])].copy()
vic_filtered = victims_df[victims_df["Year"].between(selected_years[0], selected_years[1])].copy()
jus_filtered = justice_df[justice_df["Year"].between(selected_years[0], selected_years[1])].copy()

if selected_country != "(All)":
    inc_filtered = inc_filtered[inc_filtered["Country"] == selected_country]
    vic_filtered = vic_filtered[vic_filtered["Country"] == selected_country]
    jus_filtered = jus_filtered[jus_filtered["Country"] == selected_country]

if selected_region != "(All)":
    inc_filtered = inc_filtered[inc_filtered["Region"] == selected_region]
    jus_filtered = jus_filtered[jus_filtered["Region"] == selected_region]

st.markdown("<div class='section-head'>Analysis Dashboard</div>", unsafe_allow_html=True)

if inc_filtered.empty:
    st.warning("No data available for selected filters.")
else:
    chart1_country_tot = (
        inc_filtered.groupby("Country")["Cases_Reported"]
        .sum()
        .reindex([c for c in COUNTRY_ORDER if c in inc_filtered["Country"].unique()])
        .dropna()
        .sort_values(ascending=True)
    )

    fig1, ax1 = plt.subplots(figsize=(CHART_W, CHART_H))
    fig1.patch.set_facecolor(BG_FIG)
    bar_colors = [COUNTRY_COLORS.get(c, CB_BLUE) for c in chart1_country_tot.index]
    bars = ax1.barh(
        chart1_country_tot.index,
        chart1_country_tot.values,
        color=bar_colors,
        edgecolor="white",
        linewidth=0.4,
        height=0.62,
        zorder=3,
    )
    max_val = max([b.get_width() for b in bars]) if len(bars) > 0 else 0
    for bar in bars:
        val = bar.get_width()
        formatted_val = f"{val/1e6:.2f}M" if val >= 1e6 else f"{int(val):,}"
        ax1.text(
            val + max_val * 0.01,
            bar.get_y() + bar.get_height() / 2,
            formatted_val,
            va="center",
            ha="left",
            fontsize=8.5,
            color=TEXT_C,
            fontweight="bold",
        )
    ax1.set_title("Total GBV Cases Reported by Country (2019-2025)", fontweight="bold", pad=14)
    ax1.set_xlabel("Total Cases Reported")
    ax1.xaxis.set_major_formatter(mticker.FuncFormatter(lambda x, _: f"{x/1e6:.1f}M" if x >= 1e6 else f"{int(x):,}"))
    _style_ax(ax1, "x")

    yc = inc_filtered.groupby(["Year", "Country"])["Cases_Reported"].sum().reset_index()
    years_all = sorted(yc["Year"].dropna().astype(int).unique().tolist())
    fig2 = None
    if len(years_all) > 0:
        fig2, axes2 = plt.subplots(1, 2, figsize=(CHART_W, CHART_H), gridspec_kw={"width_ratios": [1.4, 1]})
        fig2.patch.set_facecolor(BG_FIG)
        fig2.suptitle("Annual GBV Trend by Country (2019-2025)", fontsize=14, fontweight="bold", y=1.01)

        ax = axes2[0]
        grp_india = yc[yc["Country"] == "India"].sort_values("Year")
        bars_india = ax.bar(grp_india["Year"], grp_india["Cases_Reported"], color=CB_BLUE, width=0.65, zorder=3)
        for bar in bars_india:
            yval = bar.get_height()
            ax.text(bar.get_x() + bar.get_width() / 2, yval, f"{yval/1e3:.0f}K", va="bottom", ha="center", fontsize=8, color=TEXT_C)
        ax.set_title("India (primary scale)", fontsize=11, fontweight="bold")
        ax.set_xlabel("Year")
        ax.set_ylabel("Cases Reported")
        ax.yaxis.set_major_formatter(mticker.FuncFormatter(lambda x, _: f"{x/1e3:.0f}K"))
        ax.set_xticks(years_all)
        ax.tick_params(axis="x", rotation=30)
        _style_ax(ax, "y")

        ax2 = axes2[1]
        others = [c for c in COUNTRY_ORDER if c != "India" and c in yc["Country"].unique()]
        n_years = len(years_all)
        n_countries = len(others)
        if n_countries > 0:
            yc_others_data = yc[yc["Country"].isin(others)].set_index(["Year", "Country"])["Cases_Reported"]
            bar_width = 0.8 / n_countries
            x_pos_years = np.arange(n_years)
            for i, country in enumerate(others):
                offset = (i - (n_countries - 1) / 2) * bar_width
                country_cases = [yc_others_data.get((year, country), 0) for year in years_all]
                ax2.bar(
                    x_pos_years + offset,
                    country_cases,
                    bar_width,
                    color=COUNTRY_COLORS.get(country, CB_ORANGE),
                    label=country,
                    zorder=3,
                )
            ax2.set_xticks(x_pos_years)
            ax2.set_xticklabels(years_all)
            ax2.tick_params(axis="x", rotation=30)
            if 2020 in years_all:
                covid_idx = years_all.index(2020)
                ymax_others = yc[yc["Country"].isin(others)]["Cases_Reported"].max()
                ax2.axvline(x_pos_years[covid_idx], color=SPINE_C, linewidth=0.9, linestyle=":", alpha=0.6, zorder=2)
                ax2.text(x_pos_years[covid_idx] + 0.12, ymax_others * 0.97, "COVID\ndip", fontsize=7.5, color=SPINE_C, va="top", ha="left")
            ax2.legend(title="Country", title_fontsize=8, loc="upper left", bbox_to_anchor=(1.02, 1), ncol=1, fontsize=7, frameon=True)
            ax2.set_xlim(x_pos_years[0] - 0.5, x_pos_years[-1] + 0.5)
        ax2.set_title("All Other Countries", fontsize=9, fontweight="bold")
        ax2.set_xlabel("Year")
        ax2.set_ylabel("Cases Reported")
        ax2.yaxis.set_major_formatter(mticker.FuncFormatter(lambda x, _: f"{int(x):,}"))
        _style_ax(ax2, "y")

    crime_total = inc_filtered.groupby("Crime_Category")["Cases_Reported"].sum().sort_values(ascending=False)
    fig3 = None
    if not crime_total.empty:
        total_cases = int(crime_total.sum())
        crime_order = crime_total.index.tolist()
        crime_pal = {c: CB_CAT[i % len(CB_CAT)] for i, c in enumerate(crime_order)}
        labels = [f"{cat}\n{int(val):,}\n({val/total_cases*100:.1f}%)" for cat, val in zip(crime_total.index, crime_total.values)]

        fig3, ax3 = plt.subplots(figsize=(CHART_W, CHART_H))
        fig3.patch.set_facecolor(BG_FIG)
        ax3.set_facecolor(BG_FIG)
        squarify.plot(
            sizes=crime_total.values.tolist(),
            label=labels,
            color=[crime_pal[c] for c in crime_total.index],
            alpha=0.92,
            ax=ax3,
            pad=2,
            text_kwargs={"fontsize": 8, "color": "black", "fontweight": "bold"},
        )
        ax3.set_title(f"Crime Category Dominance\nTotal Cases Reported: {total_cases:,}", fontsize=14, fontweight="bold", pad=16)
        ax3.axis("off")

    res_c = (
        jus_filtered.groupby("Country")
        .apply(lambda g: g["Cases_Resolved"].sum() / g["Cases_Registered"].sum() * 100 if g["Cases_Registered"].sum() > 0 else np.nan)
        .reindex([c for c in COUNTRY_ORDER if c in jus_filtered["Country"].unique()])
        .dropna()
        .sort_values(ascending=True)
    )
    fig5 = None
    if not res_c.empty:
        fig5, ax5 = plt.subplots(figsize=(CHART_W, CHART_H))
        fig5.patch.set_facecolor(BG_FIG)
        bar_colors = [COUNTRY_COLORS.get(c, CB_BLUE) for c in res_c.index]
        bars = ax5.barh(res_c.index, res_c.values, color=bar_colors, edgecolor="white", linewidth=0.4, height=0.62, alpha=0.92, zorder=3)
        avg = res_c.mean()
        ax5.axvline(avg, color=CB_RED, linewidth=1.8, linestyle="--", zorder=4, label=f"Regional Average: {avg:.1f}%")
        for bar, val in zip(bars, res_c.values):
            ax5.text(bar.get_width() + 0.5, bar.get_y() + bar.get_height() / 2, f"{val:.1f}%", va="center", fontsize=9, color=TEXT_C, fontweight="bold")
        ax5.set_title("GBV Case Resolution Rate by Country (2019-2025)", fontweight="bold", pad=14)
        ax5.set_xlabel("Resolution Rate (%)")
        ax5.set_xlim(0, res_c.max() * 1.15)
        ax5.legend(fontsize=9.5)
        _style_ax(ax5, "x")

    heat = inc_filtered.groupby(["Country", "Crime_Category"])["Cases_Reported"].sum().unstack(fill_value=0)
    heat = heat.reindex([c for c in COUNTRY_ORDER if c in heat.index])
    fig6 = None
    if not heat.empty and heat.shape[1] > 0:
        heat_norm = heat.div(heat.sum(axis=1), axis=0) * 100
        heat_norm = heat_norm[heat_norm.mean().sort_values(ascending=False).index]
        fig6, ax6 = plt.subplots(figsize=(CHART_W, CHART_H))
        fig6.patch.set_facecolor(BG_FIG)
        sns.heatmap(
            heat_norm.round(1),
            annot=True,
            fmt=".1f",
            cmap="YlOrRd",
            linewidths=0.4,
            linecolor="#EEEEEE",
            cbar_kws={"label": "% of Country Total", "shrink": 0.8},
            ax=ax6,
            annot_kws={"size": 8.5},
        )
        ax6.set_title("Crime Category Share per Country -- Normalised (%) (2019-2025)", fontweight="bold", pad=14)
        ax6.set_xlabel("Crime Category", labelpad=8)
        ax6.set_ylabel("")
        ax6.tick_params(axis="x", rotation=35, labelsize=9)
        ax6.tick_params(axis="y", rotation=0, labelsize=9.5)

    ts = inc_filtered.groupby("Year")["Cases_Reported"].sum().sort_index()
    fig7 = None
    if len(ts) >= 3:
        ts.index = pd.to_datetime(ts.index.astype(int).astype(str), format="%Y")
        ts = ts.asfreq("YS")
        horizon = 2
        future_years = [ts.index[-1].year + i for i in range(1, horizon + 1)]
        fc_idx = pd.to_datetime([str(y) for y in future_years], format="%Y")

        if HW_AVAILABLE and len(ts) >= 4:
            model = ExponentialSmoothing(ts, trend="add", seasonal=None, initialization_method="estimated")
            fit = model.fit(optimized=True)
            fc = fit.forecast(horizon)
            resid_std = float(np.nanstd(fit.resid))
        else:
            x = np.arange(len(ts), dtype=float)
            slope, intercept = np.polyfit(x, ts.values.astype(float), 1)
            fx = np.arange(len(ts), len(ts) + horizon, dtype=float)
            fc_vals = intercept + slope * fx
            fc = pd.Series(fc_vals, index=fc_idx)
            fitted = intercept + slope * x
            resid_std = float(np.nanstd(ts.values.astype(float) - fitted))

        ci_l = np.maximum(fc.values - 1.96 * resid_std, 0)
        ci_u = fc.values + 1.96 * resid_std

        fig7, ax7 = plt.subplots(figsize=(CHART_W, CHART_H))
        fig7.patch.set_facecolor(BG_FIG)
        ax7.fill_between(ts.index, ts.values, alpha=0.10, color=CB_BLUE, zorder=2)
        ax7.plot(ts.index, ts.values, color=CB_BLUE, linewidth=2.4, marker="o", markersize=6, label="Historical Annual Cases", zorder=5)
        for yr_dt, val in zip(ts.index, ts.values):
            ax7.annotate(
                f"{val/1e6:.2f}M" if val >= 1e6 else f"{int(val):,}",
                (yr_dt, val),
                textcoords="offset points",
                xytext=(0, 9),
                fontsize=7.5,
                ha="center",
                color=TEXT_C,
            )
        ax7.fill_between(fc_idx, ci_l, ci_u, alpha=0.18, color=CB_ORANGE, label="95% Confidence Band")
        ax7.plot(fc_idx, fc.values, color=CB_ORANGE, linewidth=2.5, linestyle="--", marker="D", markersize=7, label="Forecast")
        ax7.axvline(ts.index[-1], color=TEXT_C, linewidth=1.2, linestyle=":", alpha=0.55, label="Forecast Start")
        peak_val = fc.values.max()
        peak_dt = fc_idx[fc.values.argmax()]
        ax7.annotate(
            f"~{int(peak_val):,} cases\n{peak_dt.year}",
            xy=(peak_dt, peak_val),
            xytext=(28, 28),
            textcoords="offset points",
            fontsize=9,
            color=TEXT_C,
            fontweight="bold",
            arrowprops=dict(arrowstyle="->", color=TEXT_C, lw=1.4),
        )
        ax7.set_title("South Asia GBV -- Annual Regional Forecast (2019-2027)", fontweight="bold", pad=14)
        ax7.set_xlabel("Year")
        ax7.set_ylabel("Annual Cases Reported")
        ax7.yaxis.set_major_formatter(mticker.FuncFormatter(lambda x, _: f"{x/1e6:.1f}M" if x >= 1e6 else f"{int(x):,}"))
        ax7.legend(loc="upper left", fontsize=8.5)
        _style_ax(ax7, "y")

    # Order by insight priority: forecast and trends first, then comparative diagnostics.
    row1_col1, row1_col2, row1_col3 = st.columns(ROW1_WIDTHS)
    with row1_col1:
        if fig7 is not None:
            _render_same_height(fig7)
        else:
            st.info("Forecast chart not available for selected filters.")
    with row1_col2:
        if fig2 is not None:
            _render_same_height(fig2)
        else:
            st.info("Trend chart not available for selected filters.")
    with row1_col3:
        _render_same_height(fig1)

    row2_col1, row2_col2, row2_col3 = st.columns(ROW2_WIDTHS)
    with row2_col1:
        if fig5 is not None:
            _render_same_height(fig5)
        else:
            st.info("Resolution chart not available for selected filters.")
    with row2_col2:
        if fig3 is not None:
            _render_same_height(fig3)
        else:
            st.info("Crime category chart not available for selected filters.")
    with row2_col3:
        if fig6 is not None:
            _render_same_height(fig6)
        else:
            st.info("Heatmap chart not available for selected filters.")

    # Advanced chart 7: geospatial choropleth (country burden intensity).
    fig7_geo = None
    if PLOTLY_AVAILABLE:
        iso_map = {
            "India": "IND",
            "Pakistan": "PAK",
            "Bangladesh": "BGD",
            "Nepal": "NPL",
            "Sri Lanka": "LKA",
            "Afghanistan": "AFG",
            "Maldives": "MDV",
            "Bhutan": "BTN",
        }
        geo_data = (
            inc_filtered.groupby("Country")["Cases_Reported"]
            .sum()
            .reset_index()
            .rename(columns={"Cases_Reported": "Total_Cases"})
        )
        geo_data["ISO"] = geo_data["Country"].map(iso_map)
        geo_data = geo_data.dropna(subset=["ISO"]).copy()
        if not geo_data.empty:
            geo_data["Intensity"] = np.log1p(geo_data["Total_Cases"])
            geo_data["Cases_Label"] = geo_data["Total_Cases"].apply(
                lambda x: f"{x/1e6:.2f}M" if x >= 1e6 else f"{int(x):,}"
            )
            fig7_geo = px.choropleth(
                geo_data,
                locations="ISO",
                color="Intensity",
                hover_name="Country",
                hover_data={
                    "ISO": False,
                    "Intensity": False,
                    "Cases_Label": True,
                    "Total_Cases": ":,",
                },
                color_continuous_scale="OrRd",
                projection="natural earth",
                title="<b>Chart 7: Geospatial GBV Burden (2019-2025)</b>",
                labels={"Cases_Label": "Cases", "Total_Cases": "Total Cases"},
            )
            fig7_geo.update_geos(
                showcountries=True,
                countrycolor="#CCCCCC",
                showcoastlines=True,
                coastlinecolor="#AAAAAA",
                showland=True,
                landcolor="#F5F5F0",
                showocean=True,
                oceancolor="#EAF3FA",
                center={"lat": 25, "lon": 75},
                projection_scale=3.5,
            )
            fig7_geo.update_layout(
                paper_bgcolor=BG_FIG,
                plot_bgcolor=BG_FIG,
                height=520,
                margin={"r": 0, "t": 52, "l": 0, "b": 0},
                coloraxis_colorbar=dict(title="Case Intensity (log scale)", len=0.7),
                font=dict(family="DejaVu Sans", color=TEXT_C),
            )

    # Advanced chart 9: dual-panel butterfly (India vs remaining countries).
    fig9 = None
    start_yr, end_yr = selected_years[0], selected_years[1]
    start = (
        inc_filtered[inc_filtered["Year"] == start_yr]
        .groupby("Country")["Cases_Reported"]
        .sum()
        .reindex([c for c in COUNTRY_ORDER if c in inc_filtered["Country"].unique()])
    )
    end = (
        inc_filtered[inc_filtered["Year"] == end_yr]
        .groupby("Country")["Cases_Reported"]
        .sum()
        .reindex([c for c in COUNTRY_ORDER if c in inc_filtered["Country"].unique()])
    )
    cmp = pd.DataFrame({"Country": start.index, "Start": start.values, "End": end.values}).dropna()
    if not cmp.empty:
        cmp["Delta"] = cmp["End"] - cmp["Start"]
        india_df = cmp[cmp["Country"] == "India"].copy()
        others_df = cmp[cmp["Country"] != "India"].sort_values("End", ascending=True).copy()

        fig9, (ax9a, ax9b) = plt.subplots(1, 2, figsize=(15.2, 6.2), gridspec_kw={"width_ratios": [0.9, 1.5]})
        fig9.patch.set_facecolor(BG_FIG)

        if not india_df.empty:
            r = india_df.iloc[0]
            col = COUNTRY_COLORS.get("India", CB_BLUE)
            ax9a.barh([0], [-r["Start"]], color=col, alpha=0.48, height=0.55, edgecolor="white", linewidth=0.8, zorder=2)
            ax9a.barh([0], [r["End"]], color=col, alpha=0.92, height=0.55, edgecolor="white", linewidth=0.8, zorder=3)
            ax9a.axvline(0, color=SPINE_C, linewidth=1.2, zorder=1)
            ax9a.set_yticks([0])
            ax9a.set_yticklabels(["India"])
            lim_i = max(r["Start"], r["End"]) * 1.25
            pad_i = lim_i * 0.02
            ax9a.set_xlim(-lim_i, lim_i)
            ax9a.text(-r["Start"] * 0.5, 0, f"{int(r['Start']):,}", ha="center", va="center", fontsize=8.6, color=TEXT_C, fontweight="bold")
            ax9a.text(r["End"] * 0.5, 0, f"{int(r['End']):,}", ha="center", va="center", fontsize=8.6, color=TEXT_C, fontweight="bold")
            ax9a.text(pad_i * 0.25, 0, f"{r['Delta']:+,.0f}", ha="left", va="center", fontsize=8.5, color="white", fontweight="bold")

        ax9a.set_title("India (Single-Country Butterfly)", fontweight="bold", pad=10)
        ax9a.set_xlabel("Cases Reported")
        ax9a.xaxis.set_major_formatter(
            mticker.FuncFormatter(lambda x, _: f"{abs(x)/1e6:.1f}M" if abs(x) >= 1e6 else f"{int(abs(x)):,}")
        )
        _style_ax(ax9a, "x")

        y2 = np.arange(len(others_df))
        colors = [COUNTRY_COLORS.get(c, CB_ORANGE) for c in others_df["Country"]]
        ax9b.barh(y2, -others_df["Start"], color=colors, alpha=0.48, height=0.62, edgecolor="white", linewidth=0.7, zorder=2)
        ax9b.barh(y2, others_df["End"], color=colors, alpha=0.92, height=0.62, edgecolor="white", linewidth=0.7, zorder=3)
        ax9b.axvline(0, color=SPINE_C, linewidth=1.2, zorder=1)
        ax9b.set_yticks(y2)
        ax9b.set_yticklabels(others_df["Country"])

        if len(others_df) > 0:
            max_oth = max(others_df["Start"].max(), others_df["End"].max())
            pad_o = max_oth * 0.015
            lim_o = max_oth * 1.22
            ax9b.set_xlim(-lim_o, lim_o)
            for i, r in others_df.reset_index(drop=True).iterrows():
                ax9b.text(-r["Start"] * 0.5, i, f"{int(r['Start']):,}", ha="center", va="center", fontsize=7.8, color=TEXT_C, fontweight="bold")
                ax9b.text(r["End"] * 0.5, i, f"{int(r['End']):,}", ha="center", va="center", fontsize=7.8, color=TEXT_C, fontweight="bold")
                ax9b.text(pad_o * 0.25, i, f"{r['Delta']:+,.0f}", ha="left", va="center", fontsize=7.3, color="white", fontweight="bold")

        ax9b.set_title("Remaining Countries (Butterfly)", fontweight="bold", pad=10)
        ax9b.set_xlabel("Cases Reported")
        ax9b.xaxis.set_major_formatter(
            mticker.FuncFormatter(lambda x, _: f"{abs(x)/1e6:.1f}M" if abs(x) >= 1e6 else f"{int(abs(x)):,}")
        )
        _style_ax(ax9b, "x")

        h2019 = plt.Rectangle((0, 0), 1, 1, color="#A9AFC0", alpha=0.48)
        h2025 = plt.Rectangle((0, 0), 1, 1, color="#4E79A7", alpha=0.92)
        fig9.legend([h2019, h2025], [str(start_yr), str(end_yr)], loc="upper right", bbox_to_anchor=(0.985, 0.93), frameon=True, fontsize=8.5)
        fig9.suptitle(f"Chart 9: Dual-Panel Butterfly Comparison ({start_yr} vs {end_yr})", fontsize=13.5, fontweight="bold", y=1.02)

    st.markdown("<div class='section-head'>Advanced Visualizations</div>", unsafe_allow_html=True)
    advanced_options = []
    if fig7_geo is not None:
        advanced_options.append("Chart 7: Geospatial Choropleth")
    if fig9 is not None:
        advanced_options.append("Chart 9: Dual-Panel Butterfly")

    if advanced_options:
        selected_advanced = st.multiselect(
            "Choose advanced chart(s)",
            options=advanced_options,
            default=advanced_options,
        )
        if "Chart 7: Geospatial Choropleth" in selected_advanced and fig7_geo is not None:
            st.plotly_chart(fig7_geo, use_container_width=True)
        if "Chart 9: Dual-Panel Butterfly" in selected_advanced and fig9 is not None:
            st.pyplot(fig9, width="stretch")
    else:
        st.info("No advanced charts available for selected filters.")

    for fig in [fig1, fig2, fig3, fig5, fig6, fig7, fig9]:
        if fig is not None:
            plt.close(fig)

