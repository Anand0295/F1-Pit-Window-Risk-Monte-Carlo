import numpy as np
import pandas as pd
import streamlit as st

st.set_page_config(page_title="F1 Pit-Window Risk & Undercut Simulator", layout="wide")


@st.cache_data
def load_real_lap_stats():
    df = pd.read_csv("data/f1_laps_raw.csv")
    df["lap_time"] = pd.to_numeric(df["lap_time"], errors="coerce")
    clean = df.dropna(subset=["lap_time"])
    clean = clean[clean["lap_time"] < 130]
    return clean


df = load_real_lap_stats()
st.title("F1 Pit-Window Risk & Undercut Monte Carlo Simulator")

with st.sidebar:
    st.header("Uncertainty Parameters")
    n_sims = st.slider("Monte Carlo Rollouts", 200, 5000, 1000, 200)
    sc_prob = st.slider("Safety Car Probability", 0.0, 0.6, 0.18, 0.02)
    pit_loss_mean = st.slider("Green-Flag Pit Loss (s)", 18.0, 26.0, 21.5, 0.5)
    pit_sigma = st.slider("Pit-Stop Std Dev (s)", 0.2, 2.5, 0.7, 0.1)
    traffic_gap = st.slider("Re-Entry Traffic Penalty (s)", 0.0, 5.0, 1.2, 0.2)
    undercut_gain = st.slider("Fresh-Tyre Pace Gain (s/lap)", 0.3, 2.0, 0.9, 0.1)

rng = np.random.default_rng(42)
real_lap_std = float(df["lap_time"].std())

pit_losses = rng.normal(pit_loss_mean, pit_sigma, n_sims)
sc_mask = rng.random(n_sims) < sc_prob
pit_losses = np.where(sc_mask, pit_losses * 0.55, pit_losses)
traffic = rng.exponential(traffic_gap, n_sims)
pace_gain = rng.normal(undercut_gain * 3.0, real_lap_std * 0.15, n_sims)

# Net 3-lap undercut delta vs staying out (negative = undercut gains position/time)
net_delta = (pit_losses + traffic - pit_loss_mean) - pace_gain
success_rate = float((net_delta < 0).mean())

with st.container(border=True):
    m1, m2, m3 = st.columns(3)
    m1.metric("Undercut Success Probability", f"{success_rate:.1%}")
    m2.metric("Expected Net Time Delta", f"{net_delta.mean():+.2f} s")
    m3.metric("P95 Downside Risk", f"{np.percentile(net_delta, 95):+.2f} s")

with st.container(border=True):
    st.subheader("Simulated Net Undercut Time Delta Distribution")
    hist_vals, edges = np.histogram(net_delta, bins=25)
    hist_df = pd.DataFrame({"Net Delta (s)": np.round((edges[:-1] + edges[1:]) / 2, 2), "Simulations": hist_vals})
    st.bar_chart(hist_df.set_index("Net Delta (s)"))
