#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Created on Mon Dec  7 09:03:25 2026

@author: onlyoneman_peteradjetey
"""

import pandas as pd
import numpy as np

monthly_returns= pd.read_csv("/Users/onlyoneman_peteradjetey/fund.due_diligence/crsp_mf_monthly_returns_5funds_2016_2025.csv")
SP_500_returns= pd.read_csv("/Users/onlyoneman_peteradjetey/fund.due_diligence/crsp_sp500_monthly_2016_2025.csv")
factor_monthly= pd.read_csv("/Users/onlyoneman_peteradjetey/fund.due_diligence/ff_factors_monthly_2016_2025.csv")

monthly_returns["caldt"] = pd.to_datetime(monthly_returns["caldt"])
monthly_returns["month"] = monthly_returns["caldt"].dt.to_period("M")


SP_500_returns["MthCalDt"] = pd.to_datetime(SP_500_returns["MthCalDt"])
SP_500_returns["month"] = SP_500_returns["MthCalDt"].dt.to_period("M")

factor_monthly["dateff"] = pd.to_datetime(factor_monthly["dateff"])
factor_monthly["month"] = factor_monthly["dateff"].dt.to_period("M")

fund_wide= monthly_returns.pivot(index="month", columns="crsp_fundno", values="mret")
fund_wide.shape


sp500=SP_500_returns.set_index("month") ["MthTotRet"]
rf=factor_monthly.set_index("month") ["rf"]

returns=fund_wide.copy()
returns["sp500"]=sp500
returns["rf"]=rf


returns.isna().sum()

returns=returns.rename(columns ={19157:"MFS_Research",
                31238:"Vanguard_PRIMECAP",
                44388:"AF_Fundamental_Investors",
                51150:"JPM_US_Equity",
                86355:"TRP_Dividend_Growth"})


returns.head()

"returns_monthly_clean.csv:"
returns.to_csv("/Users/onlyoneman_peteradjetey/fund.due_diligence/returns_monthly_clean.csv")











