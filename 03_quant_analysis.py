#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Created on Mon Dec  7 13:30:23 2026

@author: onlyoneman_peteradjetey
"""

import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
import matplotlib.dates as mdates


returns= pd.read_csv("/Users/onlyoneman_peteradjetey/fund.due_diligence/returns_monthly_clean.csv", index_col="month")
growth=(1 + returns).prod()

ann_return=(growth**(1/10))-1

funds=["MFS_Research", "Vanguard_PRIMECAP",  "AF_Fundamental_Investors", "JPM_US_Equity",  "TRP_Dividend_Growth"]
fund_ret = returns[funds]
excess=fund_ret.sub(returns["sp500"],axis=0)
hit_rate=(excess > 0).mean()

vol=(returns.std())*(12**0.5)
tracking_error=(excess.std())*(12**0.5)

sharpe=(ann_return[funds]-ann_return["rf"])/vol[funds]
sharpe_sp500=(ann_return["sp500"]-ann_return["rf"])/vol["sp500"]
info_ratio=(ann_return[funds]-ann_return["sp500"])/tracking_error

wealth=(1 + returns).cumprod()
peak= wealth.cummax()
drawdown=wealth/peak-1
drawdown.idxmin()
growth_3y= (1 + returns).rolling(36).apply(np.prod)
ann_3y=growth_3y.dropna()
ann_3y = ( ann_3y** (1/3)) - 1
rel_3y=ann_3y[funds].sub(ann_3y["sp500"], axis=0)
trigger_rate= (rel_3y <-0.015).mean()
rel_3y.tail(1)
up_months=returns["sp500"]>0
up_months.sum()

up_capture=returns.loc[up_months, funds].mean()/returns.loc[up_months, "sp500"].mean()
down_months=returns["sp500"]<0
down_capture=returns.loc[down_months, funds].mean()/returns.loc[down_months, "sp500"].mean()

fees=pd.Series({"MFS_Research":	0.0045,
                "Vanguard_PRIMECAP":	0.0030,
                "AF_Fundamental_Investors":	0.0028,
                "JPM_US_Equity":	0.0044,
                "TRP_Dividend_Growth":	0.0050})

fees=pd.Series({"MFS_Research":	0.0045,
"Vanguard_PRIMECAP":	0.0030,
"AF_Fundamental_Investors":	0.0028,
"JPM_US_Equity":	0.0044,
"TRP_Dividend_Growth":	0.0050})
gross_excess= (ann_return[funds]+fees)-ann_return["sp500"]
net_excess=ann_return[funds]-ann_return["sp500"]

summary = pd.DataFrame({
    "Ann return": ann_return[funds],
    "Excess vs S&P": net_excess,
    "Hit rate": hit_rate,
    "Volatility": vol[funds],
    "Tracking error": tracking_error,
    "Sharpe": sharpe,
    "Info ratio": info_ratio,
    "Max drawdown": drawdown.min()[funds],
    "3y breach share": trigger_rate,
    "Latest 3y excess": rel_3y.iloc[-1],
    "Up capture": up_capture,
    "Down capture": down_capture,
    "Fee": fees,
})
print(summary.round(3))
summary.to_csv("/Users/onlyoneman_peteradjetey/fund.due_diligence/phase3_summary.csv")


fig, ax = plt.subplots(figsize=(10, 5.6))
dates = pd.to_datetime(wealth.index)

labels = {"MFS_Research": "MFS Research",
          "Vanguard_PRIMECAP": "Vanguard PRIMECAP",
          "AF_Fundamental_Investors": "AF Fundamental Inv.",
          "JPM_US_Equity": "JPM US Equity",
          "TRP_Dividend_Growth": "T. Rowe Dividend Growth"}

for f in funds:
    ax.plot(dates, wealth[f], label=labels[f])
    
ax.plot(dates, wealth["sp500"], color="grey", linestyle="--", label="S&P 500")
ax.legend()
ax.set_title("Growth of $1, Jan 2016 to Dec 2025 (net of fees)", loc="left", fontweight="bold")
ax.set_ylabel("Value of $1 invested Jan 2016")
ax.spines["top"].set_visible(False)
ax.spines["right"].set_visible(False)
ax.grid(axis="y", color="#e6e8eb")
ax.legend(frameon=False, loc="upper left")
for f in funds:
    last_value = wealth[f].iloc[-1]
    print(f, last_value)
    ax.text(dates[-1], last_value, f"  {labels[f]}  ${last_value:.2f}", va="center", fontsize=8)
    
    ax.set_xlim(dates[0], dates[-1] + pd.Timedelta(days=900))
    
fig.savefig("/Users/onlyoneman_peteradjetey/fund.due_diligence/growth_of_1.png", dpi=150, bbox_inches="tight")  
    
plt.show()

rel_pp = rel_3y * 100
dates_3y = pd.to_datetime(rel_3y.index)
fig, axes = plt.subplots(1, 5, figsize=(14, 3.8), sharey=True)   
for ax, f in zip(axes, funds):
    ax.plot(dates_3y, rel_pp[f])
    ax.axhline(0, color="#8c959f", linewidth=1)
    ax.axhline(-1.5, color="#ec4647", linewidth=1, linestyle="--")
    ax.set_title(labels[f], loc="left", fontsize=9)
    ax.xaxis.set_major_locator(mdates.YearLocator(3))
    ax.xaxis.set_major_formatter(mdates.DateFormatter("%Y"))
    ax.axhspan(-12, -1.5, color="#fbe9e9", zorder=0)
    ax.spines["top"].set_visible(False)
    ax.spines["right"].set_visible(False)
ax.set_ylim(-10.5, 7)
    
axes[0].set_ylabel("Rolling 3-yr excess, pp a year")
fig.suptitle("Rolling 3-year return minus S&P 500 TR", x=0.01, ha="left", fontweight="bold")
fig.tight_layout()
fig.savefig("/Users/onlyoneman_peteradjetey/fund.due_diligence/rolling_3y_excess.png", dpi=150, bbox_inches="tight")
plt.show()
    
    
    
    
    
    
    
    
    