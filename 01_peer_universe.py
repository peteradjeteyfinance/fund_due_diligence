#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Created on Sun Dec  6 11:08:18 2026

@author: onlyoneman_peteradjetey
"""

import pandas as pd
import numpy as np
pd.set_option("display.max_colwidth", None)
quart_summary=pd.read_csv("/Users/onlyoneman_peteradjetey/fund.due_diligence/crsp_mf_fund_summary_2015Q1_2025Q4.csv")
quart_summary["first_offer_dt"] = pd.to_datetime(quart_summary["first_offer_dt"])

# exploration: confirmed LCCE is the only code for Large-Cap Core
quart_summary["lipper_class_name"].unique()
quart_summary.loc[quart_summary["lipper_class_name"]=="Large-Cap Core Funds","lipper_class"].value_counts()

latest=quart_summary[quart_summary["caldt"]=="2025-12-31"]
lcce_latest= latest[latest["lipper_class"]== "LCCE"]
lcce_latest["crsp_fundno"].nunique()
lcce_latest["crsp_portno"].nunique()



lcce_latest["index_fund_flag"].value_counts(dropna=False)
active_latest= lcce_latest[lcce_latest["index_fund_flag"].isna()].copy()

active_latest["exp_ratio"].isna().sum()
active_latest["exp_ratio"].isna().mean()

active_latest["exp_ratio"].describe()
latest_fee=quart_summary.groupby("crsp_fundno")["exp_ratio"].last()

active_latest["exp_ratio_filled"]= active_latest["crsp_fundno"].map(latest_fee)
active_latest["exp_ratio"].isna().sum()


active_fee=active_latest[active_latest["exp_ratio_filled"].notna()]
active_fee.loc[active_fee["exp_ratio_filled"]==0,["fund_name", "crsp_portno","tna_latest"]]

active_fee_clean=active_fee[active_fee["exp_ratio_filled"]!=0]
cheapest_idx=active_fee_clean.groupby("crsp_portno")["exp_ratio_filled"].idxmin()
peer_classes = active_fee_clean.loc[cheapest_idx]
peer_fee= peer_classes[peer_classes["exp_ratio_filled"]<=0.0075].copy()
fund_start= quart_summary.groupby("crsp_portno")["first_offer_dt"].min()

peer_fee["fund_start"] = peer_fee["crsp_portno"].map(fund_start)

peer_track=peer_fee[peer_fee["fund_start"]<="2015-12-31"].copy()
peer_track.shape


fund_size=latest.groupby("crsp_portno")["tna_latest"].sum()

peer_track["fund_size"] = peer_track["crsp_portno"].map(fund_size)
peer_size=peer_track[peer_track["fund_size"]>=1000].copy()



in_peer=quart_summary["crsp_portno"].isin(peer_size["crsp_portno"]) 
since2016=quart_summary["caldt"]>="2016-01-01"
history=quart_summary[ in_peer & since2016].copy()
history["crsp_portno"].nunique()

history["is_core"]=history["lipper_class"]=="LCCE"
history["is_core"].mean()

style_score = history.groupby("crsp_portno")["is_core"].mean()
style_score.describe()

peer_size["style_score"] = peer_size["crsp_portno"].map(style_score)
peer_style=peer_size[peer_size["style_score"]>=0.8].copy()
peer_style = peer_style.sort_values("fund_size", ascending=False)

peer_style.to_csv("/Users/onlyoneman_peteradjetey/fund.due_diligence/peer_style_37.csv", index=False)












