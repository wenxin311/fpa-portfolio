# ---------- Segment economics as pictures ----------
# Needs data/processed/sbux_segments_fy2025.csv (add it to FILES in the first cell, or it is fetched here)
from pathlib import Path
f25 = "data/processed/sbux_segments_fy2025.csv"
if not Path(f25).exists() and REPO_RAW:
    pd.read_csv(f"{REPO_RAW}/sbux_segments_fy2025.csv").to_csv(f25, index=False)
FY25 = pd.read_csv(f25).pivot(index="line", columns="segment", values="usd_m")
assert abs((FY25.loc["rev_total"].sum()) - 37184.4) < 0.15, "FY2025 revenue does not tie to the 10-K (37,184.4)"

# A) Size x margin = profit. Bar WIDTH = revenue, HEIGHT = margin, so AREA = operating income
seg_rev = seg.iloc[:, 0].astype(float)
seg_oi = seg.iloc[:, 1].astype(float)
seg_m = seg_oi / seg_rev * 100
names = ["North America", "International<br>(post-China run rate)", "Channel<br>Development"]
left = np.concatenate([[0], np.cumsum(seg_rev.values)[:-1]])
figA = go.Figure(go.Bar(
    x=left + seg_rev.values / 2, y=seg_m.values, width=seg_rev.values * 0.985,
    marker_color=[BLUE, ORANGE, GRAY],
    text=[f"<b>{n}</b><br>Revenue ${r/1000:,.1f}B<br>Margin {m:.1f}%<br>Op. income ${o/1000:,.2f}B"
          for n, r, m, o in zip(names[:2], seg_rev[:2], seg_m[:2], seg_oi[:2])] + [""],   # bar too narrow: label above
    customdata=[f"{n.replace('<br>', ' ')}: revenue ${r/1000:,.1f}B, margin {m:.1f}%, op. income ${o/1000:,.2f}B"
                for n, r, m, o in zip(names, seg_rev, seg_m, seg_oi)],
    textposition="inside", insidetextanchor="start", textangle=0, textfont=dict(color="white", size=12),
    hovertemplate="%{customdata}<extra></extra>"))
figA.add_annotation(x=left[2] + seg_rev.iloc[2] / 2, y=seg_m.iloc[2], yshift=8, xanchor="right", yanchor="bottom",
                    showarrow=False, align="right", font=dict(color=INK, size=12),
                    text=f"<b>Channel Development</b><br>Revenue ${seg_rev.iloc[2]/1000:,.1f}B · Margin {seg_m.iloc[2]:.1f}%"
                         f"<br>Op. income ${seg_oi.iloc[2]/1000:,.2f}B")
figA.update_layout(
    title=dict(text="Where the profit comes from: width = revenue, height = margin, area = operating income (FY2026, before restructuring)",
               font=dict(color=INK, size=15)),
    template="simple_white", height=480, showlegend=False, margin=dict(t=70),
    xaxis=dict(title="Cumulative revenue (USD m)", tickformat=",", range=[0, seg_rev.sum()], color=INK2),
    yaxis=dict(title="Operating margin (%)", range=[0, 62], ticksuffix="%", gridcolor="#eeeeee", showgrid=True, color=INK2))
figA.write_html("outputs/segment_size_margin.html", include_plotlyjs=True)
figA.show()

# B) North America margin bridge FY2025 -> FY2026: which cost lines moved the margin (percentage points)
na25, na26 = FY25["North America"], FY26["North America"]
rev25, rev26 = na25["rev_total"], na26[["rev_co", "rev_lic", "rev_other"]].sum()
lines_ = [("Product & distribution<br>(coffee prices)", "pd"), ("Coffeehouse opex<br>(labour, rent)", "ch_opex"),
          ("Other opex", "other_opex"), ("D&A", "da"), ("G&A<br>(support costs)", "ga")]
m25 = (rev25 - na25[["pd", "ch_opex", "other_opex", "da", "ga"]].sum()) / rev25 * 100
m26 = (rev26 - na26[["pd", "ch_opex", "other_opex", "da", "ga"]].sum()) / rev26 * 100
steps_ = [-(na26[k] / rev26 - na25[k] / rev25) * 100 for _, k in lines_]   # cost ratio up -> margin down
assert abs(m25 + sum(steps_) - m26) < 1e-9
figB = go.Figure(go.Waterfall(
    x=["FY2025 margin"] + [l for l, _ in lines_] + ["FY2026 margin"],
    y=[m25] + steps_ + [0], measure=["absolute"] + ["relative"] * len(steps_) + ["total"],
    text=[f"{m25:.1f}%"] + [f"{s:+.2f}" for s in steps_] + [f"{m26:.1f}%"], textposition="outside",
    increasing=dict(marker=dict(color=BLUE)), decreasing=dict(marker=dict(color=RED)),
    totals=dict(marker=dict(color=GRAY)), connector=dict(line=dict(color="#cccccc", width=1)),
    hovertemplate="%{x}<br>%{y:+.2f} pts<extra></extra>"))
figB.update_layout(
    title=dict(text="North America operating margin before restructuring, FY2025 → FY2026 (percentage points)", font=dict(color=INK, size=15)),
    template="simple_white", height=480, showlegend=False, margin=dict(t=70, b=90),
    yaxis=dict(range=[12, 15], ticksuffix="%", gridcolor="#eeeeee", showgrid=True, color=INK2), xaxis=dict(color=INK2),
    annotations=[dict(text="Blue = helped margin · Red = hurt margin", x=1, y=1.06, xref="paper", yref="paper",
                      xanchor="right", showarrow=False, font=dict(color=INK2))])
figB.write_html("outputs/na_margin_bridge.html", include_plotlyjs=True)
figB.show()

na_mix = pd.DataFrame({"FY2025 % of revenue": [na25[k] / rev25 * 100 for _, k in lines_] + [m25],
                       "FY2026 % of revenue": [na26[k] / rev26 * 100 for _, k in lines_] + [m26]},
                      index=[l.replace("<br>", " ") for l, _ in lines_] + ["Operating margin"])
na_mix["Change (pts)"] = na_mix.iloc[:, 1] - na_mix.iloc[:, 0]
na_mix.round(2)
