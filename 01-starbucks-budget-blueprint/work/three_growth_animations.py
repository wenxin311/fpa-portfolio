# ---------- Three animated views of coffeehouse growth ----------
w = stores_wide.set_index(["market", "model"])[YEARS]
short = {"Company-operated": "co-op", "Licensed": "licensed"}

# China switched ownership model in FY2026: view it as one market in growth charts
w_cn = pd.concat([w.drop(index="China", level=0),
                  w.loc[["China"]].groupby(level=0).sum().assign(model="Combined").set_index("model", append=True)])
labels = [f"{m} ({short.get(t, 'both models')})" for m, t in w_cn.index]
colors = [BLUE if t == "Company-operated" else ORANGE if t == "Licensed" else GRAY for _, t in w_cn.index]
play_buttons = lambda d: [dict(type="buttons", x=0, y=-0.08, xanchor="left", buttons=[dict(label="▶ Play", method="animate",
                          args=[None, dict(frame=dict(duration=d, redraw=True), fromcurrent=True)])])]
year_slider = lambda yrs: [dict(active=0, x=0.1, len=0.85, y=-0.05, currentvalue=dict(prefix="Fiscal year: "),
                           steps=[dict(label=y, method="animate", args=[[y], dict(frame=dict(duration=0, redraw=True),
                           mode="immediate")]) for y in yrs])]

# 1) Who is growing fastest? YoY growth vs the same market's prior year
yoy = (w_cn.pct_change(axis=1) * 100).iloc[:, 1:]
order = yoy["FY2026"].sort_values().index
def yoy_bar(y):
    s = yoy.loc[order, y]
    return [go.Bar(x=s, y=[labels[list(w_cn.index).index(i)] for i in order], orientation="h",
                   marker_color=[colors[list(w_cn.index).index(i)] for i in order],
                   text=[f"{v:+.1f}%" for v in s], textposition="outside", cliponaxis=False,
                   hovertemplate="%{y}<br>%{x:+.1f}% vs prior year<extra></extra>")]
yrs = list(yoy.columns)
fig1 = go.Figure(data=yoy_bar(yrs[0]), frames=[go.Frame(data=yoy_bar(y), name=y,
                 layout=go.Layout(title_text=f"1 · Who is growing fastest? Coffeehouse growth vs prior year, {y}")) for y in yrs])
fig1.update_layout(title=dict(text=f"1 · Who is growing fastest? Coffeehouse growth vs prior year, {yrs[0]}", font=dict(color=INK, size=16)),
                   template="simple_white", height=620, margin=dict(l=230, r=60, t=70, b=120), showlegend=False,
                   xaxis=dict(title="Change vs prior year (%)", range=[-12, 42], zeroline=True, gridcolor="#eeeeee", showgrid=True),
                   annotations=[dict(text="Blue = company-operated · Orange = licensed · Gray = China, both models",
                                     x=1, y=1.04, xref="paper", yref="paper", xanchor="right", showarrow=False, font=dict(color=INK2))],
                   updatemenus=play_buttons(1500), sliders=year_slider(yrs))
fig1.write_html("outputs/anim_1_yoy_growth.html", include_plotlyjs=True, auto_play=False)
fig1.show()

# 2) Where is the weight of the portfolio? Share of all coffeehouses (treemap: model -> market)
def treemap(y):
    v = w[y]
    tot = v.sum()
    ids = ["All"] + list(dict.fromkeys(t for _, t in v.index)) + [f"{t}/{m}" for m, t in v.index]
    parents = [""] + ["All"] * 2 + [t for _, t in v.index]
    vals = [tot] + [v.xs(t, level=1).sum() for t in ["Company-operated", "Licensed"]] + list(v.values)
    lab = [f"All coffeehouses"] + ["Company-operated", "Licensed"] + [m for m, _ in v.index]
    col = ["#ffffff", BLUE, ORANGE] + [BLUE if t == "Company-operated" else ORANGE for _, t in v.index]
    return [go.Treemap(ids=ids, parents=parents, values=vals, labels=lab, branchvalues="total", sort=False,
                       marker=dict(colors=col, line=dict(color="white", width=2)),
                       texttemplate="<b>%{label}</b><br>%{value:,}<br>%{percentRoot:.1%}", textfont=dict(color="white"),
                       hovertemplate="%{label}<br>%{value:,} coffeehouses<br>%{percentRoot:.1%} of all<extra></extra>")]
fig2 = go.Figure(data=treemap(YEARS[0]), frames=[go.Frame(data=treemap(y), name=y,
                 layout=go.Layout(title_text=f"2 · Where is the weight? Share of all Starbucks coffeehouses, {y} ({w[y].sum():,})")) for y in YEARS])
fig2.update_layout(title=dict(text=f"2 · Where is the weight? Share of all Starbucks coffeehouses, {YEARS[0]} ({w[YEARS[0]].sum():,})",
                              font=dict(color=INK, size=16)), height=620, margin=dict(t=70, l=10, r=10, b=120),
                   updatemenus=play_buttons(1500), sliders=year_slider(YEARS))
fig2.write_html("outputs/anim_2_portfolio_share.html", include_plotlyjs=True, auto_play=False)
fig2.show()

# 3) Who drives total growth? Contribution in percentage points of last year's total (waterfall)
contrib = w_cn.diff(axis=1).iloc[:, 1:] / w.sum().shift(1).iloc[1:] * 100
c_order = contrib["FY2026"].sort_values(ascending=False).index
def contrib_wf(y):
    s = contrib.loc[c_order, y]
    total = s.sum()
    return [go.Waterfall(x=[labels[list(w_cn.index).index(i)] for i in c_order] + ["Total growth"],
                         y=list(s) + [0], measure=["relative"] * len(s) + ["total"],
                         text=[f"{v:+.2f}" for v in s] + [f"{total:+.1f}%"], textposition="outside", cliponaxis=False,
                         increasing=dict(marker=dict(color=BLUE)), decreasing=dict(marker=dict(color=RED)),
                         totals=dict(marker=dict(color=GRAY)), connector=dict(line=dict(color="#cccccc", width=1)),
                         hovertemplate="%{x}<br>%{y:+.2f} pts<extra></extra>")]
fig3 = go.Figure(data=contrib_wf(yrs[0]), frames=[go.Frame(data=contrib_wf(y), name=y,
                 layout=go.Layout(title_text=f"3 · Who drives total growth? Contribution to coffeehouse growth, {y} (pts)")) for y in yrs])
fig3.update_layout(title=dict(text=f"3 · Who drives total growth? Contribution to coffeehouse growth, {yrs[0]} (pts)", font=dict(color=INK, size=16)),
                   template="simple_white", height=620, margin=dict(t=70, b=200), showlegend=False,
                   yaxis=dict(title="Percentage points of prior-year total", range=[-0.6, 6.5], gridcolor="#eeeeee", showgrid=True),
                   xaxis=dict(tickangle=-40),
                   annotations=[dict(text="Blue = adds · Red = subtracts · Gray = total coffeehouse growth",
                                     x=1, y=1.04, xref="paper", yref="paper", xanchor="right", showarrow=False, font=dict(color=INK2))],
                   updatemenus=[dict(type="buttons", x=0, y=-0.55, xanchor="left", buttons=[dict(label="▶ Play", method="animate",
                                args=[None, dict(frame=dict(duration=1500, redraw=True), fromcurrent=True)])])],
                   sliders=[dict(active=0, x=0.1, len=0.85, y=-0.5, currentvalue=dict(prefix="Fiscal year: "),
                                 steps=[dict(label=y, method="animate", args=[[y], dict(frame=dict(duration=0, redraw=True),
                                 mode="immediate")]) for y in yrs])])
fig3.write_html("outputs/anim_3_growth_contribution.html", include_plotlyjs=True, auto_play=False)
fig3.show()
