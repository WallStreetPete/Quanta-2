# QuantaAlpha — Complete Factor Dossier

_Generated from `data/factorlib/all_factors_library.json`. Total: **105 factors** across **35 trajectories**._

## What the columns mean

- **IC** — daily Pearson correlation between predicted score and forward 2-day return (mean over test window). Tells you if the factor ranks stocks right.
- **IC IR** — IC mean ÷ IC std × √252. Annualized info ratio of the IC time series — measures *consistency* of the signal.
- **Rank IC** — Spearman version (rank correlation), more robust to outliers. Primary factor-quality metric in the industry.
- **Strategy AAR (net)** — annualized return of TopK-Dropout portfolio (buy top 50, drop 5 worst daily, equal-weight, 1bp round-trip cost).
- **Sharpe (strategy)** — annualized return ÷ annualized vol. >1 good, >2 great.
- **Excess AAR** — Strategy AAR minus benchmark (^GSPC) AAR. Positive = beat S&P 500.
- **MDD** — Max drawdown of strategy (peak-to-trough). Smaller magnitude is better.
- **Calmar** — AAR / |MDD|. Return per unit of pain.

**Caveat:** factors created before 2026-05-13 18:11 were tested on 2019-01 to 2020-11 (1.86 yrs). Factors created after were tested on 2023-01 to 2026-05 (3.4 yrs OOS — the disciplined test). Compare ribbons within each regime.

---

## Master leaderboard (sorted by Excess AAR DESC)

| # | Factor name | Test window | Excess AAR | Strat AAR | Sharpe | MDD | Rank IC | IC IR |
|---|-------------|-------------|-----------|-----------|--------|-----|---------|-------|
| 1 | **Return_Acceleration_20_60** | 2019-2020 | +10.39% | +32.82% | +1.13 | -38.14% | +0.0120 | +1.63 |
| 2 | **Risk_Adjusted_Momentum_60D** | 2019-2020 | +10.39% | +32.82% | +1.13 | -38.14% | +0.0120 | +1.63 |
| 3 | **Acceleration_Rank_Combined_20_60** | 2019-2020 | +10.39% | +32.82% | +1.13 | -38.14% | +0.0120 | +1.63 |
| 4 | **VDA_Price_Divergence_20D** | 2019-2020 | +10.39% | +32.82% | +1.13 | -38.14% | +0.0120 | +1.63 |
| 5 | **UpVol_Ratio_RetRank_20D** | 2019-2020 | +10.39% | +32.82% | +1.13 | -38.14% | +0.0120 | +1.63 |
| 6 | **VDA_MomResidual_20D** | 2019-2020 | +10.39% | +32.82% | +1.13 | -38.14% | +0.0120 | +1.63 |
| 7 | **Capitulation_Volume_Zscore_20D** | 2019-2020 | +7.90% | +29.30% | +1.00 | -38.73% | +0.0071 | +0.87 |
| 8 | **Capitulation_Composite_Score** | 2019-2020 | +7.90% | +29.30% | +1.00 | -38.73% | +0.0071 | +0.87 |
| 9 | **Drawdown_From_52W_High** | 2019-2020 | +7.90% | +29.30% | +1.00 | -38.73% | +0.0071 | +0.87 |
| 10 | **Jump_Ratio_MeanReversion_20D** | 2019-2020 | +7.90% | +29.30% | +1.00 | -38.73% | +0.0071 | +0.87 |
| 11 | **Jump_Ratio_Raw_20D** | 2019-2020 | +7.90% | +29.30% | +1.00 | -38.73% | +0.0071 | +0.87 |
| 12 | **BPV_Ratio_Momentum_Signal_20D** | 2019-2020 | +7.90% | +29.30% | +1.00 | -38.73% | +0.0071 | +0.87 |
| 13 | **Volume_Momentum_Fusion_Factor** | 2019-2020 | +1.63% | +22.16% | +0.83 | -41.80% | +0.0085 | +1.23 |
| 14 | **Volume_Surge_Return_Accel_Factor** | 2019-2020 | +1.63% | +22.16% | +0.83 | -41.80% | +0.0085 | +1.23 |
| 15 | **Intraday_Volume_MomAccel_Factor** | 2019-2020 | +1.63% | +22.16% | +0.83 | -41.80% | +0.0085 | +1.23 |
| 16 | **Intraday_Dominance_Ratio_20D** | 2019-2020 | +1.63% | +22.16% | +0.83 | -41.80% | +0.0085 | +1.23 |
| 17 | **Intraday_Range_Efficiency_20D** | 2019-2020 | +1.63% | +22.16% | +0.83 | -41.80% | +0.0085 | +1.23 |
| 18 | **Composite_Intraday_Momentum_20D** | 2019-2020 | +1.63% | +22.16% | +0.83 | -41.80% | +0.0085 | +1.23 |
| 19 | **Volume_Surge_ATR_Compression_5_14** | 2023-2026 | +1.08% | +23.11% | +1.31 | -18.46% | +0.0139 | +2.18 |
| 20 | **Proximity_52W_Extreme_Exhaustion** | 2023-2026 | +1.08% | +23.11% | +1.31 | -18.46% | +0.0139 | +2.18 |
| 21 | **ATR_Compression_Near_Extreme_14_252** | 2023-2026 | +1.08% | +23.11% | +1.31 | -18.46% | +0.0139 | +2.18 |
| 22 | **Volume_Surge_Drawdown_Factor** | 2019-2020 | -1.31% | +18.68% | +0.74 | -40.80% | +0.0040 | +0.51 |
| 23 | **Range_Compression_Breakout_Factor** | 2019-2020 | -1.31% | +18.68% | +0.74 | -40.80% | +0.0040 | +0.51 |
| 24 | **Capitulation_Composite_Simple_Factor** | 2019-2020 | -1.31% | +18.68% | +0.74 | -40.80% | +0.0040 | +0.51 |
| 25 | **UpVolume_Ratio_20D** | 2019-2020 | -1.31% | +18.68% | +0.74 | -40.80% | +0.0040 | +0.51 |
| 26 | **RealizedVariance_252D** | 2019-2020 | -1.31% | +18.68% | +0.74 | -40.80% | +0.0040 | +0.51 |
| 27 | **NegAutoCorr_ReturnMeanReversion_252D** | 2019-2020 | -1.31% | +18.68% | +0.74 | -40.80% | +0.0040 | +0.51 |
| 28 | **Gap_Reversal_Signal_20D** | 2019-2020 | -3.70% | +17.25% | +0.79 | -33.41% | +0.0089 | +1.24 |
| 29 | **Liquidity_Stress_Spread_20D** | 2019-2020 | -3.70% | +17.25% | +0.79 | -33.41% | +0.0089 | +1.24 |
| 30 | **Volume_Adjusted_Gap_Reversal_20D** | 2019-2020 | -3.70% | +17.25% | +0.79 | -33.41% | +0.0089 | +1.24 |
| 31 | **Idiosyncratic_Momentum_63D** | 2023-2026 | -4.71% | +16.54% | +1.09 | -18.18% | +0.0066 | +1.07 |
| 32 | **Residual_Momentum_ZScore_Rank_63D** | 2023-2026 | -4.71% | +16.54% | +1.09 | -18.18% | +0.0066 | +1.07 |
| 33 | **Idiosyncratic_Vol_Adjusted_Momentum_63D** | 2023-2026 | -4.71% | +16.54% | +1.09 | -18.18% | +0.0066 | +1.07 |
| 34 | **Volume_Surge_Buying_Pressure_10D** | 2023-2026 | -4.90% | +15.91% | +0.96 | -21.05% | +0.0122 | +1.83 |
| 35 | **ATR_Compression_Volume_Factor_14D** | 2023-2026 | -4.90% | +15.91% | +0.96 | -21.05% | +0.0122 | +1.83 |
| 36 | **Price_Extreme_Buying_Pressure_Factor** | 2023-2026 | -4.90% | +15.91% | +0.96 | -21.05% | +0.0122 | +1.83 |
| 37 | **Gap_Volume_Reversion_Factor** | 2023-2026 | -7.02% | +13.57% | +0.88 | -18.53% | +0.0077 | +1.22 |
| 38 | **Gap_VolumeTrend_Divergence_Factor** | 2023-2026 | -7.02% | +13.57% | +0.88 | -18.53% | +0.0077 | +1.22 |
| 39 | **LowVolume_Gap_Reversal_Signal** | 2023-2026 | -7.02% | +13.57% | +0.88 | -18.53% | +0.0077 | +1.22 |
| 40 | **Idio_Momentum_Sharpe_63D** | 2023-2026 | -7.72% | +12.49% | +0.78 | -21.29% | +0.0119 | +1.83 |
| 41 | **Idio_Momentum_Raw_63D** | 2023-2026 | -7.72% | +12.49% | +0.78 | -21.29% | +0.0119 | +1.83 |
| 42 | **Idio_Vol_Adjusted_Return_21D** | 2023-2026 | -7.72% | +12.49% | +0.78 | -21.29% | +0.0119 | +1.83 |
| 43 | **Price_Volume_Divergence_15_60** | 2023-2026 | -7.94% | +12.47% | +0.79 | -22.56% | +0.0066 | +0.94 |
| 44 | **Momentum_VolRatio_Divergence_15D** | 2023-2026 | -7.94% | +12.47% | +0.79 | -22.56% | +0.0066 | +0.94 |
| 45 | **Return_VolSlope_Divergence_15D** | 2023-2026 | -7.94% | +12.47% | +0.79 | -22.56% | +0.0066 | +0.94 |
| 46 | **Excess_Return_Momentum_20D** | 2023-2026 | -8.06% | +12.49% | +0.85 | -15.74% | +0.0071 | +1.15 |
| 47 | **Revision_Velocity_Signal_5D_10D** | 2023-2026 | -8.06% | +12.49% | +0.85 | -15.74% | +0.0071 | +1.15 |
| 48 | **Momentum_Level_Velocity_Combined_20D** | 2023-2026 | -8.06% | +12.49% | +0.85 | -15.74% | +0.0071 | +1.15 |
| 49 | **Idiosyncratic_Momentum_63D** | 2023-2026 | -8.17% | +12.23% | +0.81 | -19.60% | +0.0053 | +0.90 |
| 50 | **Intraday_BuyPressure_10D** | 2023-2026 | -8.17% | +12.23% | +0.81 | -19.60% | +0.0053 | +0.90 |
| 51 | **Composite_IdioBuy_Factor** | 2023-2026 | -8.17% | +12.23% | +0.81 | -19.60% | +0.0053 | +0.90 |
| 52 | **CLR_Expansion_Signal_20D** | 2019-2020 | -8.26% | +11.16% | +0.54 | -38.24% | +0.0081 | +1.59 |
| 53 | **Range_Compression_Streak_20D** | 2019-2020 | -8.26% | +11.16% | +0.54 | -38.24% | +0.0081 | +1.59 |
| 54 | **Breakout_Direction_Score_20D** | 2019-2020 | -8.26% | +11.16% | +0.54 | -38.24% | +0.0081 | +1.59 |
| 55 | **MeanReversion_AutoCorr_Var_Factor** | 2019-2020 | -8.26% | +11.16% | +0.54 | -38.24% | +0.0081 | +1.59 |
| 56 | **RealizedVar_12M_Factor** | 2019-2020 | -8.26% | +11.16% | +0.54 | -38.24% | +0.0081 | +1.59 |
| 57 | **NegAutoCorr_12M_Factor** | 2019-2020 | -8.26% | +11.16% | +0.54 | -38.24% | +0.0081 | +1.59 |
| 58 | **Revision_Momentum_20D** | 2023-2026 | -8.97% | +11.19% | +0.73 | -18.33% | +0.0074 | +1.18 |
| 59 | **Dispersion_Compression_Ratio_5_60** | 2023-2026 | -8.97% | +11.19% | +0.73 | -18.33% | +0.0074 | +1.18 |
| 60 | **Info_Crystallization_Composite** | 2023-2026 | -8.97% | +11.19% | +0.73 | -18.33% | +0.0074 | +1.18 |
| 61 | **ATR_Spike_Reversion_Factor** | 2023-2026 | -9.00% | +11.48% | +0.86 | -18.03% | +0.0065 | +1.08 |
| 62 | **Range_Compression_Expansion_Signal** | 2023-2026 | -9.00% | +11.48% | +0.86 | -18.03% | +0.0065 | +1.08 |
| 63 | **Volatility_Regime_Reversion_Factor** | 2023-2026 | -9.00% | +11.48% | +0.86 | -18.03% | +0.0065 | +1.08 |
| 64 | **Intraday_Range_Position_VW_10D** | 2023-2026 | -9.35% | +11.08% | +0.81 | -16.60% | +0.0045 | +0.74 |
| 65 | **Intraday_BuyPressure_Count_10D** | 2023-2026 | -9.35% | +11.08% | +0.81 | -16.60% | +0.0045 | +0.74 |
| 66 | **Intraday_Range_Momentum_Diff_10D** | 2023-2026 | -9.35% | +11.08% | +0.81 | -16.60% | +0.0045 | +0.74 |
| 67 | **Accrual_Proxy_20_60** | 2023-2026 | -10.05% | +9.81% | +0.64 | -22.93% | +0.0067 | +1.09 |
| 68 | **Volume_Trend_Accrual_Proxy** | 2023-2026 | -10.05% | +9.81% | +0.64 | -22.93% | +0.0067 | +1.09 |
| 69 | **Return_Volume_Divergence_Accrual** | 2023-2026 | -10.05% | +9.81% | +0.64 | -22.93% | +0.0067 | +1.09 |
| 70 | **Intraday_ZScore_3D_63W** | 2023-2026 | -10.25% | +9.80% | +0.68 | -19.78% | +0.0057 | +0.95 |
| 71 | **Intraday_vs_Overnight_Dominance_20D** | 2023-2026 | -10.25% | +9.80% | +0.68 | -19.78% | +0.0057 | +0.95 |
| 72 | **Intraday_Reversal_Rank_63D** | 2023-2026 | -10.25% | +9.80% | +0.68 | -19.78% | +0.0057 | +0.95 |
| 73 | **Shadow_Asymmetry_10D** | 2023-2026 | -10.25% | +9.80% | +0.68 | -19.78% | +0.0057 | +0.95 |
| 74 | **Closing_Range_Position_10D** | 2023-2026 | -10.25% | +9.80% | +0.68 | -19.78% | +0.0057 | +0.95 |
| 75 | **Body_Decisiveness_10D** | 2023-2026 | -10.25% | +9.80% | +0.68 | -19.78% | +0.0057 | +0.95 |
| 76 | **Range_Compression_Close_Bias_10D** | 2023-2026 | -10.50% | +9.55% | +0.69 | -19.25% | +0.0062 | +0.94 |
| 77 | **Range_Compression_Score_20D** | 2023-2026 | -10.50% | +9.55% | +0.69 | -19.25% | +0.0062 | +0.94 |
| 78 | **Close_Position_Compression_Interaction_5D** | 2023-2026 | -10.50% | +9.55% | +0.69 | -19.25% | +0.0062 | +0.94 |
| 79 | **MomentumReversion_BollingerDeviation_5D** | 2023-2026 | -10.56% | +9.30% | +0.63 | -18.54% | +0.0061 | +0.91 |
| 80 | **MomentumReversion_OpenCloseRange_5D** | 2023-2026 | -10.56% | +9.30% | +0.63 | -18.54% | +0.0061 | +0.91 |
| 81 | **MomentumReversion_RSI_VolNorm_20D** | 2023-2026 | -10.56% | +9.30% | +0.63 | -18.54% | +0.0061 | +0.91 |
| 82 | **ATR_Spike_Volume_Divergence_Factor** | 2023-2026 | -10.65% | +9.28% | +0.66 | -19.18% | +0.0073 | +1.21 |
| 83 | **Compression_Expansion_Signal_Factor** | 2023-2026 | -10.65% | +9.28% | +0.66 | -19.18% | +0.0073 | +1.21 |
| 84 | **Volume_Quality_MeanReversion_Factor** | 2023-2026 | -10.65% | +9.28% | +0.66 | -19.18% | +0.0073 | +1.21 |
| 85 | **Overnight_Gap_LiquidityAdj_20D** | 2023-2026 | -10.91% | +8.94% | +0.63 | -18.86% | +0.0079 | +1.22 |
| 86 | **Overnight_Gap_VolNorm_Signed_20D** | 2023-2026 | -10.91% | +8.94% | +0.63 | -18.86% | +0.0079 | +1.22 |
| 87 | **Gap_To_AvgDolVol_Rank_20D** | 2023-2026 | -10.91% | +8.94% | +0.63 | -18.86% | +0.0079 | +1.22 |
| 88 | **Intraday_Directional_Consistency_20D** | 2023-2026 | -11.38% | +8.32% | +0.58 | -20.25% | +0.0079 | +1.27 |
| 89 | **Price_Efficiency_Ratio_20D** | 2023-2026 | -11.38% | +8.32% | +0.58 | -20.25% | +0.0079 | +1.27 |
| 90 | **Volume_Trend_Slope_40D** | 2023-2026 | -11.38% | +8.32% | +0.58 | -20.25% | +0.0079 | +1.27 |
| 91 | **VWAP_Momentum_Divergence_5D** | 2023-2026 | -12.26% | +7.23% | +0.51 | -20.12% | +0.0058 | +0.74 |
| 92 | **Volume_Confirmed_Momentum_Rank_5D** | 2023-2026 | -12.26% | +7.23% | +0.51 | -20.12% | +0.0058 | +0.74 |
| 93 | **Low_Volume_Momentum_Penalty_5D** | 2023-2026 | -12.26% | +7.23% | +0.51 | -20.12% | +0.0058 | +0.74 |
| 94 | **Price_Efficiency_Intraday_Consistency_20** | 2023-2026 | -12.29% | +7.37% | +0.55 | -16.47% | +0.0080 | +1.33 |
| 95 | **ShortVol_Freq_LongVol_Slope_Composite** | 2023-2026 | -12.29% | +7.37% | +0.55 | -16.47% | +0.0080 | +1.33 |
| 96 | **Triple_Screen_Momentum_20** | 2023-2026 | -12.29% | +7.37% | +0.55 | -16.47% | +0.0080 | +1.33 |
| 97 | **Kyle_Lambda_Ratio_20D** | 2019-2020 | — | — | — | — | — | — |
| 98 | **Kyle_Lambda_Divergence_Trend_20D** | 2019-2020 | — | — | — | — | — | — |
| 99 | **Kyle_Lambda_Volume_Weighted_Ratio_20D** | 2019-2020 | — | — | — | — | — | — |
| 100 | **Close_Position_Ratio_20D** | 2019-2020 | — | — | — | — | — | — |
| 101 | **Ranked_Close_Position_Ratio_20D** | 2019-2020 | — | — | — | — | — | — |
| 102 | **Volume_Weighted_Close_Position_10D** | 2019-2020 | — | — | — | — | — | — |
| 103 | **Volume_Surge_Return_Signal_1D** | 2019-2020 | — | — | — | — | +0.0091 | +1.36 |
| 104 | **Volume_Surge_Positive_Return_Rank_5D** | 2019-2020 | — | — | — | — | +0.0091 | +1.36 |
| 105 | **Volume_Return_Momentum_5D** | 2019-2020 | — | — | — | — | +0.0091 | +1.36 |

---

## Per-factor detail

### Return_Acceleration_20_60

- **factor_id:** `da0a00c8b177603b`
- **trajectory:** `e2f3b4ff7edc`
- **created:** 2026-05-13T17:55:43 (2019-2020 test regime)
- **phase:** mutation, round 1
- **expression:** `(TS_MEAN($return, 20) - TS_MEAN($return, 60)) / (TS_STD($return, 60) + 1e-8)`

**What it does:**

Captures short-term return acceleration by measuring how much the 20-day mean return exceeds the 60-day mean return, normalized by 60-day realized volatility. A high value indicates the stock is accelerating upward relative to its medium-term trend, proxying for institutional repricing dynamics.

**Metrics:**

| Metric | Value |
|--------|-------|
| Excess AAR (vs ^GSPC, net of 1bp cost) | +10.39% |
| Excess Sharpe | +1.11 |
| Excess MDD | -13.43% |
| Strategy AAR (net) | +32.82% |
| Strategy AAR (gross, no cost) | +39.67% |
| Strategy Sharpe (net) | +1.13 |
| Strategy MDD | -38.14% |
| Benchmark (^GSPC) AAR | +20.56% |
| Annual cost drag | +5.03% |
| Avg daily turnover | +20.07% |
| IC mean | +0.0127 |
| IC std | +0.1086 |
| IC IR (annualized) | +1.85 |
| Rank IC mean | +0.0120 |
| Rank IC std | +0.1169 |
| Rank IC IR (annualized) | +1.63 |

### Risk_Adjusted_Momentum_60D

- **factor_id:** `fbc4393713ca8ab3`
- **trajectory:** `e2f3b4ff7edc`
- **created:** 2026-05-13T17:55:43 (2019-2020 test regime)
- **phase:** mutation, round 1
- **expression:** `RANK(TS_MEAN($return, 60) / (TS_STD($return, 60) + 1e-8))`

**What it does:**

Measures the cross-sectional rank of the 60-day Sharpe-like momentum (mean return divided by return volatility over 60 days). High-ranking stocks exhibit persistent risk-adjusted outperformance, capturing institutional repricing of securities with improving fundamentals.

**Metrics:**

| Metric | Value |
|--------|-------|
| Excess AAR (vs ^GSPC, net of 1bp cost) | +10.39% |
| Excess Sharpe | +1.11 |
| Excess MDD | -13.43% |
| Strategy AAR (net) | +32.82% |
| Strategy AAR (gross, no cost) | +39.67% |
| Strategy Sharpe (net) | +1.13 |
| Strategy MDD | -38.14% |
| Benchmark (^GSPC) AAR | +20.56% |
| Annual cost drag | +5.03% |
| Avg daily turnover | +20.07% |
| IC mean | +0.0127 |
| IC std | +0.1086 |
| IC IR (annualized) | +1.85 |
| Rank IC mean | +0.0120 |
| Rank IC std | +0.1169 |
| Rank IC IR (annualized) | +1.63 |

### Acceleration_Rank_Combined_20_60

- **factor_id:** `0879a922bdb14e43`
- **trajectory:** `e2f3b4ff7edc`
- **created:** 2026-05-13T17:55:43 (2019-2020 test regime)
- **phase:** mutation, round 1
- **expression:** `RANK((TS_MEAN($return, 20) - TS_MEAN($return, 60)) / (TS_STD($return, 60) + 1e-8)) + RANK(TS_MEAN($return, 60) / (TS_STD($return, 60) + 1e-8))`

**What it does:**

Combines cross-sectional rank of return acceleration (20-day vs 60-day) with the cross-sectional rank of risk-adjusted 60-day momentum to form a composite signal. This captures both the direction of momentum change and its risk-adjusted level, filtering out noise from volatile low-quality stocks.

**Metrics:**

| Metric | Value |
|--------|-------|
| Excess AAR (vs ^GSPC, net of 1bp cost) | +10.39% |
| Excess Sharpe | +1.11 |
| Excess MDD | -13.43% |
| Strategy AAR (net) | +32.82% |
| Strategy AAR (gross, no cost) | +39.67% |
| Strategy Sharpe (net) | +1.13 |
| Strategy MDD | -38.14% |
| Benchmark (^GSPC) AAR | +20.56% |
| Annual cost drag | +5.03% |
| Avg daily turnover | +20.07% |
| IC mean | +0.0127 |
| IC std | +0.1086 |
| IC IR (annualized) | +1.85 |
| Rank IC mean | +0.0120 |
| Rank IC std | +0.1169 |
| Rank IC IR (annualized) | +1.63 |

### VDA_Price_Divergence_20D

- **factor_id:** `41d44fd67bc1ea06`
- **trajectory:** `5d36361304a6`
- **created:** 2026-05-13T17:56:41 (2019-2020 test regime)
- **phase:** mutation, round 1
- **expression:** `ZSCORE((SUMIF($volume, 20, $return > 0) - SUMIF($volume, 20, $return <= 0)) / (TS_SUM($volume, 20) + 1e-8)) - ZSCORE(TS_SUM($return, 20))`

**What it does:**

Volume Directional Asymmetry minus price trend rank. Computes the fraction of 20-day volume on up-days minus down-days (VDA), then subtracts the cross-sectional z-score of 20-day cumulative return. High VDA with low cumulative return yields a high positive score, capturing stealthy institutional accumulation.

**Metrics:**

| Metric | Value |
|--------|-------|
| Excess AAR (vs ^GSPC, net of 1bp cost) | +10.39% |
| Excess Sharpe | +1.11 |
| Excess MDD | -13.43% |
| Strategy AAR (net) | +32.82% |
| Strategy AAR (gross, no cost) | +39.67% |
| Strategy Sharpe (net) | +1.13 |
| Strategy MDD | -38.14% |
| Benchmark (^GSPC) AAR | +20.56% |
| Annual cost drag | +5.03% |
| Avg daily turnover | +20.07% |
| IC mean | +0.0127 |
| IC std | +0.1086 |
| IC IR (annualized) | +1.85 |
| Rank IC mean | +0.0120 |
| Rank IC std | +0.1169 |
| Rank IC IR (annualized) | +1.63 |

### UpVol_Ratio_RetRank_20D

- **factor_id:** `20d8bb7d88af79fe`
- **trajectory:** `5d36361304a6`
- **created:** 2026-05-13T17:56:41 (2019-2020 test regime)
- **phase:** mutation, round 1
- **expression:** `RANK(SUMIF($volume, 20, $return > 0) / (TS_SUM($volume, 20) + 1e-8)) - RANK(TS_SUM($return, 20))`

**What it does:**

Up-volume ratio (fraction of 20-day volume on positive-return days) combined with negative 20-day price trend rank. Uses RANK instead of ZSCORE for robustness to outliers. High up-volume ratio with low price rank signals potential mean-reversion upside.

**Metrics:**

| Metric | Value |
|--------|-------|
| Excess AAR (vs ^GSPC, net of 1bp cost) | +10.39% |
| Excess Sharpe | +1.11 |
| Excess MDD | -13.43% |
| Strategy AAR (net) | +32.82% |
| Strategy AAR (gross, no cost) | +39.67% |
| Strategy Sharpe (net) | +1.13 |
| Strategy MDD | -38.14% |
| Benchmark (^GSPC) AAR | +20.56% |
| Annual cost drag | +5.03% |
| Avg daily turnover | +20.07% |
| IC mean | +0.0127 |
| IC std | +0.1086 |
| IC IR (annualized) | +1.85 |
| Rank IC mean | +0.0120 |
| Rank IC std | +0.1169 |
| Rank IC IR (annualized) | +1.63 |

### VDA_MomResidual_20D

- **factor_id:** `3883302f795510cf`
- **trajectory:** `5d36361304a6`
- **created:** 2026-05-13T17:56:41 (2019-2020 test regime)
- **phase:** mutation, round 1
- **expression:** `ZSCORE((SUMIF($volume, 20, $return > 0) - SUMIF($volume, 20, $return <= 0)) / (TS_SUM($volume, 20) + 1e-8)) - ZSCORE(TS_RANK($close, 20))`

**What it does:**

Volume directional asymmetry (VDA) over 20 days, where VDA is the signed volume imbalance normalized by total volume. The factor is further adjusted by subtracting the 20-day momentum to isolate the divergence component between informed volume flow and price trend.

**Metrics:**

| Metric | Value |
|--------|-------|
| Excess AAR (vs ^GSPC, net of 1bp cost) | +10.39% |
| Excess Sharpe | +1.11 |
| Excess MDD | -13.43% |
| Strategy AAR (net) | +32.82% |
| Strategy AAR (gross, no cost) | +39.67% |
| Strategy Sharpe (net) | +1.13 |
| Strategy MDD | -38.14% |
| Benchmark (^GSPC) AAR | +20.56% |
| Annual cost drag | +5.03% |
| Avg daily turnover | +20.07% |
| IC mean | +0.0127 |
| IC std | +0.1086 |
| IC IR (annualized) | +1.85 |
| Rank IC mean | +0.0120 |
| Rank IC std | +0.1169 |
| Rank IC IR (annualized) | +1.63 |

### Capitulation_Volume_Zscore_20D

- **factor_id:** `9a27ad4d059f0d62`
- **trajectory:** `28ffc0efcb68`
- **created:** 2026-05-13T17:46:50 (2019-2020 test regime)
- **phase:** original, round 0
- **expression:** `(TS_MEAN($volume, 20) - TS_MEAN($volume, 252)) / (TS_STD($volume, 252) + 1e-8)`

**What it does:**

Captures the volume z-score component of the capitulation signal: the 20-day mean volume standardized against the 252-day rolling mean and standard deviation of volume. Higher values indicate abnormal short-term volume spikes relative to the annual baseline, a key signal of selling exhaustion.

**Metrics:**

| Metric | Value |
|--------|-------|
| Excess AAR (vs ^GSPC, net of 1bp cost) | +7.90% |
| Excess Sharpe | +0.84 |
| Excess MDD | -9.05% |
| Strategy AAR (net) | +29.30% |
| Strategy AAR (gross, no cost) | +36.02% |
| Strategy Sharpe (net) | +1.00 |
| Strategy MDD | -38.73% |
| Benchmark (^GSPC) AAR | +20.56% |
| Annual cost drag | +5.07% |
| Avg daily turnover | +20.20% |
| IC mean | +0.0074 |
| IC std | +0.1248 |
| IC IR (annualized) | +0.94 |
| Rank IC mean | +0.0071 |
| Rank IC std | +0.1287 |
| Rank IC IR (annualized) | +0.87 |

### Capitulation_Composite_Score

- **factor_id:** `dac96b0a9b542dcf`
- **trajectory:** `28ffc0efcb68`
- **created:** 2026-05-13T17:46:50 (2019-2020 test regime)
- **phase:** original, round 0
- **expression:** `((TS_MEAN($volume, 20) - TS_MEAN($volume, 252)) / (TS_STD($volume, 252) + 1e-8)) * ABS(($close - TS_MAX($close, 252)) / (TS_MAX($close, 252) + 1e-8))`

**What it does:**

Composite capitulation factor combining the 20-day volume z-score (relative to 252-day baseline) with the absolute drawdown from the 52-week high. Higher values indicate stocks with simultaneous volume exhaustion and deep price dislocation, which are candidates for mean-reversion.

**Metrics:**

| Metric | Value |
|--------|-------|
| Excess AAR (vs ^GSPC, net of 1bp cost) | +7.90% |
| Excess Sharpe | +0.84 |
| Excess MDD | -9.05% |
| Strategy AAR (net) | +29.30% |
| Strategy AAR (gross, no cost) | +36.02% |
| Strategy Sharpe (net) | +1.00 |
| Strategy MDD | -38.73% |
| Benchmark (^GSPC) AAR | +20.56% |
| Annual cost drag | +5.07% |
| Avg daily turnover | +20.20% |
| IC mean | +0.0074 |
| IC std | +0.1248 |
| IC IR (annualized) | +0.94 |
| Rank IC mean | +0.0071 |
| Rank IC std | +0.1287 |
| Rank IC IR (annualized) | +0.87 |

### Drawdown_From_52W_High

- **factor_id:** `06fad89278a91b0d`
- **trajectory:** `28ffc0efcb68`
- **created:** 2026-05-13T17:46:50 (2019-2020 test regime)
- **phase:** original, round 0
- **expression:** `RANK(($close - TS_MAX($close, 252)) / (TS_MAX($close, 252) + 1e-8))`

**What it does:**

Measures the percentage drawdown of the current close price from its 52-week (252-day) rolling maximum. Negative values indicate how far below the peak the stock is trading. Deep drawdowns (more negative) combined with volume spikes identify potential capitulation events and mean-reversion opportunities.

**Metrics:**

| Metric | Value |
|--------|-------|
| Excess AAR (vs ^GSPC, net of 1bp cost) | +7.90% |
| Excess Sharpe | +0.84 |
| Excess MDD | -9.05% |
| Strategy AAR (net) | +29.30% |
| Strategy AAR (gross, no cost) | +36.02% |
| Strategy Sharpe (net) | +1.00 |
| Strategy MDD | -38.73% |
| Benchmark (^GSPC) AAR | +20.56% |
| Annual cost drag | +5.07% |
| Avg daily turnover | +20.20% |
| IC mean | +0.0074 |
| IC std | +0.1248 |
| IC IR (annualized) | +0.94 |
| Rank IC mean | +0.0071 |
| Rank IC std | +0.1287 |
| Rank IC IR (annualized) | +0.87 |

### Jump_Ratio_MeanReversion_20D

- **factor_id:** `1ef023ab11030237`
- **trajectory:** `cab450fdf615`
- **created:** 2026-05-13T17:48:04 (2019-2020 test regime)
- **phase:** original, round 0
- **expression:** `ZSCORE(-(MAX(TS_SUM(POW($return, 2), 20) - 1.5708 * TS_SUM(ABS($return) * ABS(DELAY($return, 1)), 20), 0) / (TS_SUM(POW($return, 2), 20) + 1e-8)) * SIGN(DELAY($return, 1)))`

**What it does:**

Approximates the jump ratio (jump variance / total realized variance) over a 20-day rolling window using squared log returns as realized variance and products of consecutive absolute returns as bipower variation. The factor score is the negative jump ratio multiplied by the sign of the prior day's return, so high-jump-ratio stocks with negative prior returns receive the highest positive scores, capturing mean-reversion candidates.

**Metrics:**

| Metric | Value |
|--------|-------|
| Excess AAR (vs ^GSPC, net of 1bp cost) | +7.90% |
| Excess Sharpe | +0.84 |
| Excess MDD | -9.05% |
| Strategy AAR (net) | +29.30% |
| Strategy AAR (gross, no cost) | +36.02% |
| Strategy Sharpe (net) | +1.00 |
| Strategy MDD | -38.73% |
| Benchmark (^GSPC) AAR | +20.56% |
| Annual cost drag | +5.07% |
| Avg daily turnover | +20.20% |
| IC mean | +0.0074 |
| IC std | +0.1248 |
| IC IR (annualized) | +0.94 |
| Rank IC mean | +0.0071 |
| Rank IC std | +0.1287 |
| Rank IC IR (annualized) | +0.87 |

### Jump_Ratio_Raw_20D

- **factor_id:** `35bcbbe7ba807383`
- **trajectory:** `cab450fdf615`
- **created:** 2026-05-13T17:48:04 (2019-2020 test regime)
- **phase:** original, round 0
- **expression:** `RANK(MAX(TS_SUM(POW($return, 2), 20) - 1.5708 * TS_SUM(ABS($return) * ABS(DELAY($return, 1)), 20), 0) / (TS_SUM(POW($return, 2), 20) + 1e-8))`

**What it does:**

Computes the raw jump ratio as the fraction of realized variance unexplained by bipower variation over 20 days. Higher values indicate jump-dominated price movements. Cross-sectionally ranked for comparability.

**Metrics:**

| Metric | Value |
|--------|-------|
| Excess AAR (vs ^GSPC, net of 1bp cost) | +7.90% |
| Excess Sharpe | +0.84 |
| Excess MDD | -9.05% |
| Strategy AAR (net) | +29.30% |
| Strategy AAR (gross, no cost) | +36.02% |
| Strategy Sharpe (net) | +1.00 |
| Strategy MDD | -38.73% |
| Benchmark (^GSPC) AAR | +20.56% |
| Annual cost drag | +5.07% |
| Avg daily turnover | +20.20% |
| IC mean | +0.0074 |
| IC std | +0.1248 |
| IC IR (annualized) | +0.94 |
| Rank IC mean | +0.0071 |
| Rank IC std | +0.1287 |
| Rank IC IR (annualized) | +0.87 |

### BPV_Ratio_Momentum_Signal_20D

- **factor_id:** `68ca2f94d75e0a48`
- **trajectory:** `cab450fdf615`
- **created:** 2026-05-13T17:48:04 (2019-2020 test regime)
- **phase:** original, round 0
- **expression:** `ZSCORE((1.5708 * TS_SUM(ABS($return) * ABS(DELAY($return, 1)), 20)) / (TS_SUM(POW($return, 2), 20) + 1e-8) * SIGN(DELAY($return, 1)))`

**What it does:**

Captures the ratio of bipower variation to total realized variance (continuous diffusion fraction) over 20 days, then multiplies by the sign of the prior day's return to identify momentum persistence in diffusion-dominated stocks. Stocks with high BPV ratio and positive prior returns receive high scores.

**Metrics:**

| Metric | Value |
|--------|-------|
| Excess AAR (vs ^GSPC, net of 1bp cost) | +7.90% |
| Excess Sharpe | +0.84 |
| Excess MDD | -9.05% |
| Strategy AAR (net) | +29.30% |
| Strategy AAR (gross, no cost) | +36.02% |
| Strategy Sharpe (net) | +1.00 |
| Strategy MDD | -38.73% |
| Benchmark (^GSPC) AAR | +20.56% |
| Annual cost drag | +5.07% |
| Avg daily turnover | +20.20% |
| IC mean | +0.0074 |
| IC std | +0.1248 |
| IC IR (annualized) | +0.94 |
| Rank IC mean | +0.0071 |
| Rank IC std | +0.1287 |
| Rank IC IR (annualized) | +0.87 |

### Volume_Momentum_Fusion_Factor

- **factor_id:** `a5ea9e2e7e632bf4`
- **trajectory:** `13d8b356f450`
- **created:** 2026-05-13T18:00:24 (2019-2020 test regime)
- **phase:** crossover, round 2
- **expression:** `RANK(TS_ZSCORE($volume / (DELAY($volume, 1) + 1e-8), 5)) * RANK((TS_MEAN($return, 20) - TS_MEAN($return, 60)) / (TS_STD($return, 60) + 1e-8))`

**What it does:**

Combines volume surge signal (current volume z-score over 5-day window normalized by prior day volume) with momentum acceleration signal (20-day vs 60-day mean return difference normalized by 60-day volatility). The cross-sectional rank product captures stocks where both institutional demand (volume) and trend quality (momentum acceleration) simultaneously align.

**Metrics:**

| Metric | Value |
|--------|-------|
| Excess AAR (vs ^GSPC, net of 1bp cost) | +1.63% |
| Excess Sharpe | +0.21 |
| Excess MDD | -17.77% |
| Strategy AAR (net) | +22.16% |
| Strategy AAR (gross, no cost) | +22.47% |
| Strategy Sharpe (net) | +0.83 |
| Strategy MDD | -41.80% |
| Benchmark (^GSPC) AAR | +20.56% |
| Annual cost drag | +0.25% |
| Avg daily turnover | +19.95% |
| IC mean | +0.0077 |
| IC std | +0.1052 |
| IC IR (annualized) | +1.16 |
| Rank IC mean | +0.0085 |
| Rank IC std | +0.1094 |
| Rank IC IR (annualized) | +1.23 |

### Volume_Surge_Return_Accel_Factor

- **factor_id:** `b29f76cf9f67b0db`
- **trajectory:** `13d8b356f450`
- **created:** 2026-05-13T18:00:24 (2019-2020 test regime)
- **phase:** crossover, round 2
- **expression:** `RANK(TS_RANK(DELTA($volume, 1) / ($volume + 1e-8), 5)) * RANK((TS_MEAN($return, 10) - TS_MEAN($return, 30)) / (TS_STD($return, 30) + 1e-8))`

**What it does:**

Captures volume surge using a 5-day time-series rank of relative volume change, combined with short-term return acceleration measured as the difference between 10-day and 30-day mean returns normalized by 30-day volatility. Uses shorter windows than the base hypothesis for higher sensitivity.

**Metrics:**

| Metric | Value |
|--------|-------|
| Excess AAR (vs ^GSPC, net of 1bp cost) | +1.63% |
| Excess Sharpe | +0.21 |
| Excess MDD | -17.77% |
| Strategy AAR (net) | +22.16% |
| Strategy AAR (gross, no cost) | +22.47% |
| Strategy Sharpe (net) | +0.83 |
| Strategy MDD | -41.80% |
| Benchmark (^GSPC) AAR | +20.56% |
| Annual cost drag | +0.25% |
| Avg daily turnover | +19.95% |
| IC mean | +0.0077 |
| IC std | +0.1052 |
| IC IR (annualized) | +1.16 |
| Rank IC mean | +0.0085 |
| Rank IC std | +0.1094 |
| Rank IC IR (annualized) | +1.23 |

### Intraday_Volume_MomAccel_Factor

- **factor_id:** `ebafd8ad2ac31591`
- **trajectory:** `13d8b356f450`
- **created:** 2026-05-13T18:00:25 (2019-2020 test regime)
- **phase:** crossover, round 2
- **expression:** `RANK(TS_ZSCORE(($high - $low) * $volume / ($close + 1e-8), 5)) * RANK((TS_MEAN($return, 20) - TS_MEAN($return, 60)) / (TS_STD($return, 60) + 1e-8))`

**What it does:**

Uses intraday price range as a proxy for volume-driven price impact, combined with momentum acceleration. The high-low range normalized by close captures intraday volatility amplified by volume, while the return acceleration signal uses 20-day vs 60-day momentum normalized by cross-sectional rank for robustness.

**Metrics:**

| Metric | Value |
|--------|-------|
| Excess AAR (vs ^GSPC, net of 1bp cost) | +1.63% |
| Excess Sharpe | +0.21 |
| Excess MDD | -17.77% |
| Strategy AAR (net) | +22.16% |
| Strategy AAR (gross, no cost) | +22.47% |
| Strategy Sharpe (net) | +0.83 |
| Strategy MDD | -41.80% |
| Benchmark (^GSPC) AAR | +20.56% |
| Annual cost drag | +0.25% |
| Avg daily turnover | +19.95% |
| IC mean | +0.0077 |
| IC std | +0.1052 |
| IC IR (annualized) | +1.16 |
| Rank IC mean | +0.0085 |
| Rank IC std | +0.1094 |
| Rank IC IR (annualized) | +1.23 |

### Intraday_Dominance_Ratio_20D

- **factor_id:** `aa38c57960093c76`
- **trajectory:** `33cd0b801e0f`
- **created:** 2026-05-13T18:01:12 (2019-2020 test regime)
- **phase:** mutation, round 1
- **expression:** `RANK(TS_SUM(($close - $open) / ($open + 1e-8), 20) / (ABS(TS_SUM(($open - DELAY($close, 1)) / (DELAY($close, 1) + 1e-8), 20)) + 1e-8))`

**What it does:**

Measures the ratio of cumulative intraday (open-to-close) returns to the absolute cumulative overnight (close-to-open) returns over a 20-day rolling window. A high value indicates that informed intraday trading consistently dominates overnight noise, signaling institutional accumulation or distribution and predicting sustained directional momentum.

**Metrics:**

| Metric | Value |
|--------|-------|
| Excess AAR (vs ^GSPC, net of 1bp cost) | +1.63% |
| Excess Sharpe | +0.21 |
| Excess MDD | -17.77% |
| Strategy AAR (net) | +22.16% |
| Strategy AAR (gross, no cost) | +22.47% |
| Strategy Sharpe (net) | +0.83 |
| Strategy MDD | -41.80% |
| Benchmark (^GSPC) AAR | +20.56% |
| Annual cost drag | +0.25% |
| Avg daily turnover | +19.95% |
| IC mean | +0.0077 |
| IC std | +0.1052 |
| IC IR (annualized) | +1.16 |
| Rank IC mean | +0.0085 |
| Rank IC std | +0.1094 |
| Rank IC IR (annualized) | +1.23 |

### Intraday_Range_Efficiency_20D

- **factor_id:** `f0595601820eca74`
- **trajectory:** `33cd0b801e0f`
- **created:** 2026-05-13T18:01:12 (2019-2020 test regime)
- **phase:** mutation, round 1
- **expression:** `RANK(TS_MEAN(ABS($close - $open) / ($high - $low + 1e-8), 20))`

**What it does:**

Measures the average intraday range efficiency over a 20-day window, defined as the ratio of the absolute open-to-close body to the total high-low range. A high value indicates that price moves directionally within the day with little intraday noise, confirming directional conviction and reinforcing momentum signals.

**Metrics:**

| Metric | Value |
|--------|-------|
| Excess AAR (vs ^GSPC, net of 1bp cost) | +1.63% |
| Excess Sharpe | +0.21 |
| Excess MDD | -17.77% |
| Strategy AAR (net) | +22.16% |
| Strategy AAR (gross, no cost) | +22.47% |
| Strategy Sharpe (net) | +0.83 |
| Strategy MDD | -41.80% |
| Benchmark (^GSPC) AAR | +20.56% |
| Annual cost drag | +0.25% |
| Avg daily turnover | +19.95% |
| IC mean | +0.0077 |
| IC std | +0.1052 |
| IC IR (annualized) | +1.16 |
| Rank IC mean | +0.0085 |
| Rank IC std | +0.1094 |
| Rank IC IR (annualized) | +1.23 |

### Composite_Intraday_Momentum_20D

- **factor_id:** `a021675e772da423`
- **trajectory:** `33cd0b801e0f`
- **created:** 2026-05-13T18:01:12 (2019-2020 test regime)
- **phase:** mutation, round 1
- **expression:** `ZSCORE(TS_SUM(($close - $open) / ($open + 1e-8), 20) * TS_MEAN(ABS($close - $open) / ($high - $low + 1e-8), 20))`

**What it does:**

A composite factor combining intraday return dominance and range efficiency signals. The intraday dominance is captured via the z-score of cumulative intraday returns over 20 days, multiplied by the mean range efficiency. This composite ranks stocks by the intensity and quality of informed intraday price discovery, providing a momentum-oriented signal.

**Metrics:**

| Metric | Value |
|--------|-------|
| Excess AAR (vs ^GSPC, net of 1bp cost) | +1.63% |
| Excess Sharpe | +0.21 |
| Excess MDD | -17.77% |
| Strategy AAR (net) | +22.16% |
| Strategy AAR (gross, no cost) | +22.47% |
| Strategy Sharpe (net) | +0.83 |
| Strategy MDD | -41.80% |
| Benchmark (^GSPC) AAR | +20.56% |
| Annual cost drag | +0.25% |
| Avg daily turnover | +19.95% |
| IC mean | +0.0077 |
| IC std | +0.1052 |
| IC IR (annualized) | +1.16 |
| Rank IC mean | +0.0085 |
| Rank IC std | +0.1094 |
| Rank IC IR (annualized) | +1.23 |

### Volume_Surge_ATR_Compression_5_14

- **factor_id:** `e1466b0be485b3f5`
- **trajectory:** `87faee11c2a2`
- **created:** 2026-05-13T18:27:03 (2023-2026 test regime)
- **phase:** original, round 0
- **expression:** `RANK((TS_MEAN($volume, 5) / (TS_MEAN($volume, 252) + 1e-8)) / (TS_MEAN($high - $low, 14) / (TS_MEAN($high - $low, 252) + 1e-8) + 1e-8))`

**What it does:**

Captures the exhaustion signal by computing the ratio of short-term (5-day) average volume to long-term (252-day) average volume, divided by the ratio of short-term (14-day) ATR to long-term (252-day) ATR. Higher values indicate abnormal volume participation with contracting volatility range, signaling potential mean-reversion. Cross-sectionally ranked for comparability.

**Metrics:**

| Metric | Value |
|--------|-------|
| Excess AAR (vs ^GSPC, net of 1bp cost) | +1.08% |
| Excess Sharpe | +0.17 |
| Excess MDD | -11.94% |
| Strategy AAR (net) | +23.11% |
| Strategy AAR (gross, no cost) | +23.43% |
| Strategy Sharpe (net) | +1.31 |
| Strategy MDD | -18.46% |
| Benchmark (^GSPC) AAR | +21.79% |
| Annual cost drag | +0.25% |
| Avg daily turnover | +20.13% |
| IC mean | -0.0002 |
| IC std | +0.1133 |
| IC IR (annualized) | -0.03 |
| Rank IC mean | +0.0139 |
| Rank IC std | +0.1010 |
| Rank IC IR (annualized) | +2.18 |

### Proximity_52W_Extreme_Exhaustion

- **factor_id:** `f6d4b8eb9ac94307`
- **trajectory:** `87faee11c2a2`
- **created:** 2026-05-13T18:27:03 (2023-2026 test regime)
- **phase:** original, round 0
- **expression:** `RANK((TS_MEAN($volume, 5) / (TS_MEAN($volume, 252) + 1e-8)) * (1 - MIN(($close - TS_MIN($close, 252)) / (TS_MIN($close, 252) + 1e-8), (TS_MAX($close, 252) - $close) / (TS_MAX($close, 252) + 1e-8))))`

**What it does:**

Measures proximity to 52-week price extremes combined with abnormal volume. Stocks near 52-week highs or lows with elevated short-term volume relative to long-term average receive higher exhaustion scores, indicating potential mean-reversion. Proximity is measured as the minimum distance to either the 252-day high or low, normalized by price level.

**Metrics:**

| Metric | Value |
|--------|-------|
| Excess AAR (vs ^GSPC, net of 1bp cost) | +1.08% |
| Excess Sharpe | +0.17 |
| Excess MDD | -11.94% |
| Strategy AAR (net) | +23.11% |
| Strategy AAR (gross, no cost) | +23.43% |
| Strategy Sharpe (net) | +1.31 |
| Strategy MDD | -18.46% |
| Benchmark (^GSPC) AAR | +21.79% |
| Annual cost drag | +0.25% |
| Avg daily turnover | +20.13% |
| IC mean | -0.0002 |
| IC std | +0.1133 |
| IC IR (annualized) | -0.03 |
| Rank IC mean | +0.0139 |
| Rank IC std | +0.1010 |
| Rank IC IR (annualized) | +2.18 |

### ATR_Compression_Near_Extreme_14_252

- **factor_id:** `a1ec1efe8491c862`
- **trajectory:** `87faee11c2a2`
- **created:** 2026-05-13T18:27:03 (2023-2026 test regime)
- **phase:** original, round 0
- **expression:** `RANK((TS_MEAN($high - $low, 252) / (TS_MEAN($high - $low, 14) + 1e-8)) * (1 - MIN(($close - TS_MIN($close, 252)) / ($close + 1e-8), (TS_MAX($close, 252) - $close) / ($close + 1e-8))))`

**What it does:**

Captures volatility compression near 52-week price extremes. When the 14-day ATR (approximated by mean daily range) is low relative to the 252-day ATR and the stock is near a 52-week high or low, the exhaustion signal is strongest. The factor is the product of the inverse ATR ratio and the proximity-to-extreme indicator, cross-sectionally ranked.

**Metrics:**

| Metric | Value |
|--------|-------|
| Excess AAR (vs ^GSPC, net of 1bp cost) | +1.08% |
| Excess Sharpe | +0.17 |
| Excess MDD | -11.94% |
| Strategy AAR (net) | +23.11% |
| Strategy AAR (gross, no cost) | +23.43% |
| Strategy Sharpe (net) | +1.31 |
| Strategy MDD | -18.46% |
| Benchmark (^GSPC) AAR | +21.79% |
| Annual cost drag | +0.25% |
| Avg daily turnover | +20.13% |
| IC mean | -0.0002 |
| IC std | +0.1133 |
| IC IR (annualized) | -0.03 |
| Rank IC mean | +0.0139 |
| Rank IC std | +0.1010 |
| Rank IC IR (annualized) | +2.18 |

### Volume_Surge_Drawdown_Factor

- **factor_id:** `d05931a119d582f2`
- **trajectory:** `d51a6220fece`
- **created:** 2026-05-13T18:05:28 (2019-2020 test regime)
- **phase:** crossover, round 2
- **expression:** `RANK((TS_MEAN($volume, 20) - TS_MEAN($volume, 252)) / (TS_STD($volume, 252) + 1e-8) * (TS_MAX($high, 252) - $close) / (TS_MAX($high, 252) + 1e-8))`

**What it does:**

Captures capitulation signals by combining volume surge (z-score of 20-day avg volume vs 252-day baseline) with drawdown severity from 52-week high. High values indicate abnormal volume during deep drawdowns, a key capitulation signal.

**Metrics:**

| Metric | Value |
|--------|-------|
| Excess AAR (vs ^GSPC, net of 1bp cost) | -1.31% |
| Excess Sharpe | -0.11 |
| Excess MDD | -15.39% |
| Strategy AAR (net) | +18.68% |
| Strategy AAR (gross, no cost) | +18.98% |
| Strategy Sharpe (net) | +0.74 |
| Strategy MDD | -40.80% |
| Benchmark (^GSPC) AAR | +20.56% |
| Annual cost drag | +0.25% |
| Avg daily turnover | +20.15% |
| IC mean | +0.0047 |
| IC std | +0.1159 |
| IC IR (annualized) | +0.64 |
| Rank IC mean | +0.0040 |
| Rank IC std | +0.1259 |
| Rank IC IR (annualized) | +0.51 |

### Range_Compression_Breakout_Factor

- **factor_id:** `8fdfba5ab0aa7637`
- **trajectory:** `d51a6220fece`
- **created:** 2026-05-13T18:05:28 (2019-2020 test regime)
- **phase:** crossover, round 2
- **expression:** `RANK((($high - $low) / ($close + 1e-8)) / (TS_MEDIAN(($high - $low) / ($close + 1e-8), 20) + 1e-8) * (1 - TS_RANK(DELAY(($high - $low) / ($close + 1e-8), 1), 20)))`

**What it does:**

Identifies range compression-to-expansion breakout events. Uses the ratio of today's normalized intraday range to its 20-day median as a breakout signal, gated by whether recent sessions had compressed ranges (low TS_RANK of normalized range over 20 days).

**Metrics:**

| Metric | Value |
|--------|-------|
| Excess AAR (vs ^GSPC, net of 1bp cost) | -1.31% |
| Excess Sharpe | -0.11 |
| Excess MDD | -15.39% |
| Strategy AAR (net) | +18.68% |
| Strategy AAR (gross, no cost) | +18.98% |
| Strategy Sharpe (net) | +0.74 |
| Strategy MDD | -40.80% |
| Benchmark (^GSPC) AAR | +20.56% |
| Annual cost drag | +0.25% |
| Avg daily turnover | +20.15% |
| IC mean | +0.0047 |
| IC std | +0.1159 |
| IC IR (annualized) | +0.64 |
| Rank IC mean | +0.0040 |
| Rank IC std | +0.1259 |
| Rank IC IR (annualized) | +0.51 |

### Capitulation_Composite_Simple_Factor

- **factor_id:** `28f0f4e7d37a5e60`
- **trajectory:** `d51a6220fece`
- **created:** 2026-05-13T18:05:28 (2019-2020 test regime)
- **phase:** crossover, round 2
- **expression:** `RANK(TS_ZSCORE($volume, 20) * TS_RANK(($high - $low) / ($close + 1e-8), 20) * (TS_MAX($high, 252) - $close) / (TS_MAX($high, 252) + 1e-8))`

**What it does:**

A simplified capitulation factor combining volume z-score relative to 20-day baseline and the time-series rank of intraday range expansion, weighted by drawdown magnitude. Avoids complex conditionals while preserving the core capitulation signal.

**Metrics:**

| Metric | Value |
|--------|-------|
| Excess AAR (vs ^GSPC, net of 1bp cost) | -1.31% |
| Excess Sharpe | -0.11 |
| Excess MDD | -15.39% |
| Strategy AAR (net) | +18.68% |
| Strategy AAR (gross, no cost) | +18.98% |
| Strategy Sharpe (net) | +0.74 |
| Strategy MDD | -40.80% |
| Benchmark (^GSPC) AAR | +20.56% |
| Annual cost drag | +0.25% |
| Avg daily turnover | +20.15% |
| IC mean | +0.0047 |
| IC std | +0.1159 |
| IC IR (annualized) | +0.64 |
| Rank IC mean | +0.0040 |
| Rank IC std | +0.1259 |
| Rank IC IR (annualized) | +0.51 |

### UpVolume_Ratio_20D

- **factor_id:** `a3725d13b34b0f2d`
- **trajectory:** `dddfc0517566`
- **created:** 2026-05-13T18:05:43 (2019-2020 test regime)
- **phase:** crossover, round 2
- **expression:** `RANK(SUMIF($volume, 20, $return > 0) / (TS_SUM($volume, 20) + 1e-8))`

**What it does:**

Captures the 20-day up-volume concentration by computing the fraction of total volume that occurs on positive-return days, then cross-sectionally ranked to identify stocks with abnormally high buying pressure relative to peers.

**Metrics:**

| Metric | Value |
|--------|-------|
| Excess AAR (vs ^GSPC, net of 1bp cost) | -1.31% |
| Excess Sharpe | -0.11 |
| Excess MDD | -15.39% |
| Strategy AAR (net) | +18.68% |
| Strategy AAR (gross, no cost) | +18.98% |
| Strategy Sharpe (net) | +0.74 |
| Strategy MDD | -40.80% |
| Benchmark (^GSPC) AAR | +20.56% |
| Annual cost drag | +0.25% |
| Avg daily turnover | +20.15% |
| IC mean | +0.0047 |
| IC std | +0.1159 |
| IC IR (annualized) | +0.64 |
| Rank IC mean | +0.0040 |
| Rank IC std | +0.1259 |
| Rank IC IR (annualized) | +0.51 |

### RealizedVariance_252D

- **factor_id:** `1e1af77845a8dd18`
- **trajectory:** `dddfc0517566`
- **created:** 2026-05-13T18:05:43 (2019-2020 test regime)
- **phase:** crossover, round 2
- **expression:** `RANK(TS_SUM(POW($return, 2), 252))`

**What it does:**

Measures the 252-day realized variance as the sum of squared daily returns, cross-sectionally ranked to identify high-volatility stocks that are structurally prone to mean-reversion.

**Metrics:**

| Metric | Value |
|--------|-------|
| Excess AAR (vs ^GSPC, net of 1bp cost) | -1.31% |
| Excess Sharpe | -0.11 |
| Excess MDD | -15.39% |
| Strategy AAR (net) | +18.68% |
| Strategy AAR (gross, no cost) | +18.98% |
| Strategy Sharpe (net) | +0.74 |
| Strategy MDD | -40.80% |
| Benchmark (^GSPC) AAR | +20.56% |
| Annual cost drag | +0.25% |
| Avg daily turnover | +20.15% |
| IC mean | +0.0047 |
| IC std | +0.1159 |
| IC IR (annualized) | +0.64 |
| Rank IC mean | +0.0040 |
| Rank IC std | +0.1259 |
| Rank IC IR (annualized) | +0.51 |

### NegAutoCorr_ReturnMeanReversion_252D

- **factor_id:** `b49255f3ed980a3a`
- **trajectory:** `dddfc0517566`
- **created:** 2026-05-13T18:05:43 (2019-2020 test regime)
- **phase:** crossover, round 2
- **expression:** `RANK(-TS_CORR(TS_SUM($return, 21), DELAY(TS_SUM($return, 21), 21), 12))`

**What it does:**

Captures negative return autocorrelation over 252 days by correlating the 21-day rolling return with its 21-day lag. A negative autocorrelation indicates mean-reverting price dynamics. The factor is cross-sectionally ranked with negation so higher rank means stronger mean-reversion tendency.

**Metrics:**

| Metric | Value |
|--------|-------|
| Excess AAR (vs ^GSPC, net of 1bp cost) | -1.31% |
| Excess Sharpe | -0.11 |
| Excess MDD | -15.39% |
| Strategy AAR (net) | +18.68% |
| Strategy AAR (gross, no cost) | +18.98% |
| Strategy Sharpe (net) | +0.74 |
| Strategy MDD | -40.80% |
| Benchmark (^GSPC) AAR | +20.56% |
| Annual cost drag | +0.25% |
| Avg daily turnover | +20.15% |
| IC mean | +0.0047 |
| IC std | +0.1159 |
| IC IR (annualized) | +0.64 |
| Rank IC mean | +0.0040 |
| Rank IC std | +0.1259 |
| Rank IC IR (annualized) | +0.51 |

### Gap_Reversal_Signal_20D

- **factor_id:** `5fac5d6c90b582e1`
- **trajectory:** `5b6580481458`
- **created:** 2026-05-13T18:09:55 (2019-2020 test regime)
- **phase:** mutation, round 3
- **expression:** `RANK(-1 * SIGN($open / DELAY($close, 1) - 1) * SIGN(DELAY($return, 1)))`

**What it does:**

Captures the overnight gap reversal signal: when the overnight gap direction contradicts the prior day's return direction, it signals a potential mean-reversion opportunity driven by market maker inventory dislocations. The factor is the cross-sectional rank of -1 * SIGN(gap) * SIGN(prior return), where positive values indicate a reversal regime.

**Metrics:**

| Metric | Value |
|--------|-------|
| Excess AAR (vs ^GSPC, net of 1bp cost) | -3.70% |
| Excess Sharpe | -0.49 |
| Excess MDD | -11.89% |
| Strategy AAR (net) | +17.25% |
| Strategy AAR (gross, no cost) | +17.51% |
| Strategy Sharpe (net) | +0.79 |
| Strategy MDD | -33.41% |
| Benchmark (^GSPC) AAR | +20.56% |
| Annual cost drag | +0.23% |
| Avg daily turnover | +17.87% |
| IC mean | +0.0073 |
| IC std | +0.1129 |
| IC IR (annualized) | +1.02 |
| Rank IC mean | +0.0089 |
| Rank IC std | +0.1138 |
| Rank IC IR (annualized) | +1.24 |

### Liquidity_Stress_Spread_20D

- **factor_id:** `eb55c8633c532dae`
- **trajectory:** `5b6580481458`
- **created:** 2026-05-13T18:09:55 (2019-2020 test regime)
- **phase:** mutation, round 3
- **expression:** `RANK(TS_ZSCORE(($high - $low) / ($close + 1e-8), 20))`

**What it does:**

Measures abnormal intraday price spread relative to 20-day history, normalized via z-score. Wide spreads relative to history indicate elevated liquidity stress and potential market maker inventory dislocations, which tend to mean-revert within 1-3 days.

**Metrics:**

| Metric | Value |
|--------|-------|
| Excess AAR (vs ^GSPC, net of 1bp cost) | -3.70% |
| Excess Sharpe | -0.49 |
| Excess MDD | -11.89% |
| Strategy AAR (net) | +17.25% |
| Strategy AAR (gross, no cost) | +17.51% |
| Strategy Sharpe (net) | +0.79 |
| Strategy MDD | -33.41% |
| Benchmark (^GSPC) AAR | +20.56% |
| Annual cost drag | +0.23% |
| Avg daily turnover | +17.87% |
| IC mean | +0.0073 |
| IC std | +0.1129 |
| IC IR (annualized) | +1.02 |
| Rank IC mean | +0.0089 |
| Rank IC std | +0.1138 |
| Rank IC IR (annualized) | +1.24 |

### Volume_Adjusted_Gap_Reversal_20D

- **factor_id:** `44f2908f7e901d7a`
- **trajectory:** `5b6580481458`
- **created:** 2026-05-13T18:09:55 (2019-2020 test regime)
- **phase:** mutation, round 3
- **expression:** `RANK(-1 * SIGN($open / DELAY($close, 1) - 1) * SIGN(DELAY($return, 1)) * ($volume / (TS_MEAN($volume, 20) + 1e-8)))`

**What it does:**

Combines the gap reversal signal with above-average volume as a filter. When the overnight gap contradicts the prior day's return AND volume is elevated relative to its 20-day average, the liquidity dislocation signal is stronger and mean-reversion more likely. Uses cross-sectional rank for comparability.

**Metrics:**

| Metric | Value |
|--------|-------|
| Excess AAR (vs ^GSPC, net of 1bp cost) | -3.70% |
| Excess Sharpe | -0.49 |
| Excess MDD | -11.89% |
| Strategy AAR (net) | +17.25% |
| Strategy AAR (gross, no cost) | +17.51% |
| Strategy Sharpe (net) | +0.79 |
| Strategy MDD | -33.41% |
| Benchmark (^GSPC) AAR | +20.56% |
| Annual cost drag | +0.23% |
| Avg daily turnover | +17.87% |
| IC mean | +0.0073 |
| IC std | +0.1129 |
| IC IR (annualized) | +1.02 |
| Rank IC mean | +0.0089 |
| Rank IC std | +0.1138 |
| Rank IC IR (annualized) | +1.24 |

### Idiosyncratic_Momentum_63D

- **factor_id:** `e11f059768823547`
- **trajectory:** `7e207c5fe86b`
- **created:** 2026-05-13T21:56:45 (2023-2026 test regime)
- **phase:** original, round 0
- **expression:** `ZSCORE(TS_SUM(DELAY($return - (TS_COVARIANCE($return, MEAN($return), 63) / (TS_VAR(MEAN($return), 63) + 1e-8)) * MEAN($return), 1), 63))`

**What it does:**

Computes the cross-sectional z-score of cumulative idiosyncratic (residual) returns over a 63-day window. The residual return is obtained by removing the market-beta-adjusted component from each stock's return, where the market return is approximated by the cross-sectional mean return. The cumulative residual is then standardized cross-sectionally to produce a robust ranking signal that isolates firm-specific momentum.

**Metrics:**

| Metric | Value |
|--------|-------|
| Excess AAR (vs ^GSPC, net of 1bp cost) | -4.71% |
| Excess Sharpe | -0.48 |
| Excess MDD | -16.24% |
| Strategy AAR (net) | +16.54% |
| Strategy AAR (gross, no cost) | +16.83% |
| Strategy Sharpe (net) | +1.09 |
| Strategy MDD | -18.18% |
| Benchmark (^GSPC) AAR | +21.79% |
| Annual cost drag | +0.25% |
| Avg daily turnover | +19.92% |
| IC mean | -0.0026 |
| IC std | +0.1051 |
| IC IR (annualized) | -0.39 |
| Rank IC mean | +0.0066 |
| Rank IC std | +0.0987 |
| Rank IC IR (annualized) | +1.07 |

### Residual_Momentum_ZScore_Rank_63D

- **factor_id:** `df570d0feb900a14`
- **trajectory:** `7e207c5fe86b`
- **created:** 2026-05-13T21:56:45 (2023-2026 test regime)
- **phase:** original, round 0
- **expression:** `RANK(TS_SUM(DELAY($return - TS_CORR($return, MEAN($return), 63) * (TS_STD($return, 63) / (TS_STD(MEAN($return), 63) + 1e-8)) * MEAN($return), 1), 63))`

**What it does:**

Ranks the cross-sectional z-score of cumulative residual returns over 63 days, where the residual is computed as the stock return minus the beta-scaled market return. Beta is estimated as the ratio of the rolling correlation between stock return and market return scaled by the ratio of their standard deviations over 63 days. The 1-day skip avoids microstructure bias.

**Metrics:**

| Metric | Value |
|--------|-------|
| Excess AAR (vs ^GSPC, net of 1bp cost) | -4.71% |
| Excess Sharpe | -0.48 |
| Excess MDD | -16.24% |
| Strategy AAR (net) | +16.54% |
| Strategy AAR (gross, no cost) | +16.83% |
| Strategy Sharpe (net) | +1.09 |
| Strategy MDD | -18.18% |
| Benchmark (^GSPC) AAR | +21.79% |
| Annual cost drag | +0.25% |
| Avg daily turnover | +19.92% |
| IC mean | -0.0026 |
| IC std | +0.1051 |
| IC IR (annualized) | -0.39 |
| Rank IC mean | +0.0066 |
| Rank IC std | +0.0987 |
| Rank IC IR (annualized) | +1.07 |

### Idiosyncratic_Vol_Adjusted_Momentum_63D

- **factor_id:** `202dbbd65bead3b2`
- **trajectory:** `7e207c5fe86b`
- **created:** 2026-05-13T21:56:45 (2023-2026 test regime)
- **phase:** original, round 0
- **expression:** `ZSCORE(TS_SUM(DELAY($return - MEAN($return), 1), 63) / (TS_STD(DELAY($return - MEAN($return), 1), 63) + 1e-8))`

**What it does:**

Computes the cumulative residual return over 63 days normalized by the idiosyncratic volatility (residual standard deviation), then cross-sectionally z-scored. This Sharpe-ratio-like adjustment of idiosyncratic momentum penalizes noisy signals and rewards consistent firm-specific outperformance, with a 1-day skip to avoid microstructure effects.

**Metrics:**

| Metric | Value |
|--------|-------|
| Excess AAR (vs ^GSPC, net of 1bp cost) | -4.71% |
| Excess Sharpe | -0.48 |
| Excess MDD | -16.24% |
| Strategy AAR (net) | +16.54% |
| Strategy AAR (gross, no cost) | +16.83% |
| Strategy Sharpe (net) | +1.09 |
| Strategy MDD | -18.18% |
| Benchmark (^GSPC) AAR | +21.79% |
| Annual cost drag | +0.25% |
| Avg daily turnover | +19.92% |
| IC mean | -0.0026 |
| IC std | +0.1051 |
| IC IR (annualized) | -0.39 |
| Rank IC mean | +0.0066 |
| Rank IC std | +0.0987 |
| Rank IC IR (annualized) | +1.07 |

### Volume_Surge_Buying_Pressure_10D

- **factor_id:** `6ff90a1d13980696`
- **trajectory:** `0efd20b9b167`
- **created:** 2026-05-13T18:41:44 (2023-2026 test regime)
- **phase:** crossover, round 2
- **expression:** `RANK(TS_MEAN($volume, 5) / (TS_MEAN($volume, 60) + 1e-8) * TS_MEAN(($close - $low) / ($high - $low + 1e-8), 10))`

**What it does:**

Captures institutional accumulation by combining short-term volume surge (5-day vs 20-day baseline) with persistent intraday buying pressure (10-day rolling mean of closing range position). High values indicate stocks with simultaneous volume expansion and consistent buyer dominance intraday.

**Metrics:**

| Metric | Value |
|--------|-------|
| Excess AAR (vs ^GSPC, net of 1bp cost) | -4.90% |
| Excess Sharpe | -0.53 |
| Excess MDD | -18.79% |
| Strategy AAR (net) | +15.91% |
| Strategy AAR (gross, no cost) | +16.20% |
| Strategy Sharpe (net) | +0.96 |
| Strategy MDD | -21.05% |
| Benchmark (^GSPC) AAR | +21.79% |
| Annual cost drag | +0.25% |
| Avg daily turnover | +20.03% |
| IC mean | +0.0012 |
| IC std | +0.1136 |
| IC IR (annualized) | +0.17 |
| Rank IC mean | +0.0122 |
| Rank IC std | +0.1062 |
| Rank IC IR (annualized) | +1.83 |

### ATR_Compression_Volume_Factor_14D

- **factor_id:** `57d80e53a51d3034`
- **trajectory:** `0efd20b9b167`
- **created:** 2026-05-13T18:41:44 (2023-2026 test regime)
- **phase:** crossover, round 2
- **expression:** `RANK(TS_MEAN($high - $low, 60) / (TS_MEAN($high - $low, 14) + 1e-8) * TS_MEAN($volume, 5) / (TS_MEAN($volume, 60) + 1e-8))`

**What it does:**

Measures volatility compression relative to long-term baseline combined with volume surge. The ratio of long-term average ATR to short-term ATR captures compression (values > 1 indicate compression), multiplied by relative volume to identify accumulation setups where volatility is coiling with elevated volume.

**Metrics:**

| Metric | Value |
|--------|-------|
| Excess AAR (vs ^GSPC, net of 1bp cost) | -4.90% |
| Excess Sharpe | -0.53 |
| Excess MDD | -18.79% |
| Strategy AAR (net) | +15.91% |
| Strategy AAR (gross, no cost) | +16.20% |
| Strategy Sharpe (net) | +0.96 |
| Strategy MDD | -21.05% |
| Benchmark (^GSPC) AAR | +21.79% |
| Annual cost drag | +0.25% |
| Avg daily turnover | +20.03% |
| IC mean | +0.0012 |
| IC std | +0.1136 |
| IC IR (annualized) | +0.17 |
| Rank IC mean | +0.0122 |
| Rank IC std | +0.1062 |
| Rank IC IR (annualized) | +1.83 |

### Price_Extreme_Buying_Pressure_Factor

- **factor_id:** `c9f7b277480695cb`
- **trajectory:** `0efd20b9b167`
- **created:** 2026-05-13T18:41:44 (2023-2026 test regime)
- **phase:** crossover, round 2
- **expression:** `RANK(TS_RANK($close, 252) * TS_MEAN(($close - $low) / ($high - $low + 1e-8), 10))`

**What it does:**

Combines proximity to 52-week price extremes with intraday buying pressure. Stocks near 52-week highs or lows with persistent intraday buyer dominance are rewarded. The proximity score uses TS_RANK to normalize position within the 52-week range, multiplied by 10-day average closing range position.

**Metrics:**

| Metric | Value |
|--------|-------|
| Excess AAR (vs ^GSPC, net of 1bp cost) | -4.90% |
| Excess Sharpe | -0.53 |
| Excess MDD | -18.79% |
| Strategy AAR (net) | +15.91% |
| Strategy AAR (gross, no cost) | +16.20% |
| Strategy Sharpe (net) | +0.96 |
| Strategy MDD | -21.05% |
| Benchmark (^GSPC) AAR | +21.79% |
| Annual cost drag | +0.25% |
| Avg daily turnover | +20.03% |
| IC mean | +0.0012 |
| IC std | +0.1136 |
| IC IR (annualized) | +0.17 |
| Rank IC mean | +0.0122 |
| Rank IC std | +0.1062 |
| Rank IC IR (annualized) | +1.83 |

### Gap_Volume_Reversion_Factor

- **factor_id:** `0e31c6ee06df5344`
- **trajectory:** `e0b8ef9637d5`
- **created:** 2026-05-13T21:04:24 (2023-2026 test regime)
- **phase:** crossover, round 2
- **expression:** `ZSCORE(($open - DELAY($close, 1)) / (DELAY($close, 1) + 1e-8) / (TS_MEAN($close * $volume, 20) + 1e-8) * TS_MEAN($volume, 60) / (TS_MEAN($volume, 15) + 1e-8))`

**What it does:**

Captures overnight price gaps normalized by 20-day average dollar volume, scaled by the inverse of the 15-day to 60-day volume ratio, to identify low-conviction gaps likely to mean-revert. A larger gap in a low-volume environment (ratio < 1) amplifies the signal.

**Metrics:**

| Metric | Value |
|--------|-------|
| Excess AAR (vs ^GSPC, net of 1bp cost) | -7.02% |
| Excess Sharpe | -0.74 |
| Excess MDD | -22.12% |
| Strategy AAR (net) | +13.57% |
| Strategy AAR (gross, no cost) | +13.85% |
| Strategy Sharpe (net) | +0.88 |
| Strategy MDD | -18.53% |
| Benchmark (^GSPC) AAR | +21.79% |
| Annual cost drag | +0.25% |
| Avg daily turnover | +20.06% |
| IC mean | -0.0027 |
| IC std | +0.1091 |
| IC IR (annualized) | -0.40 |
| Rank IC mean | +0.0077 |
| Rank IC std | +0.0997 |
| Rank IC IR (annualized) | +1.22 |

### Gap_VolumeTrend_Divergence_Factor

- **factor_id:** `3f205c606fa0f6d4`
- **trajectory:** `e0b8ef9637d5`
- **created:** 2026-05-13T21:04:24 (2023-2026 test regime)
- **phase:** crossover, round 2
- **expression:** `RANK(($open - DELAY($close, 1)) / (DELAY($close, 1) + 1e-8) * (-SIGN($open - DELAY($close, 1)) * SIGN(REGBETA($volume, SEQUENCE(15), 15))))`

**What it does:**

Combines the overnight gap signal with the sign of volume trend divergence: when the gap is positive but volume is declining (negative regression beta), the divergence multiplier is positive, indicating a noise-driven gap likely to revert. Uses REGBETA to estimate the 15-day volume slope.

**Metrics:**

| Metric | Value |
|--------|-------|
| Excess AAR (vs ^GSPC, net of 1bp cost) | -7.02% |
| Excess Sharpe | -0.74 |
| Excess MDD | -22.12% |
| Strategy AAR (net) | +13.57% |
| Strategy AAR (gross, no cost) | +13.85% |
| Strategy Sharpe (net) | +0.88 |
| Strategy MDD | -18.53% |
| Benchmark (^GSPC) AAR | +21.79% |
| Annual cost drag | +0.25% |
| Avg daily turnover | +20.06% |
| IC mean | -0.0027 |
| IC std | +0.1091 |
| IC IR (annualized) | -0.40 |
| Rank IC mean | +0.0077 |
| Rank IC std | +0.0997 |
| Rank IC IR (annualized) | +1.22 |

### LowVolume_Gap_Reversal_Signal

- **factor_id:** `658317b3b59d43e7`
- **trajectory:** `e0b8ef9637d5`
- **created:** 2026-05-13T21:04:24 (2023-2026 test regime)
- **phase:** crossover, round 2
- **expression:** `RANK(-SIGN($open - DELAY($close, 1)) * (1 - TS_MEAN($volume, 15) / (TS_MEAN($volume, 60) + 1e-8)))`

**What it does:**

Identifies overnight gaps that occur when the 15-day average volume is below the 60-day average volume, indicating thin liquidity. The gap signal is gated by the volume ratio condition and signed to predict mean reversion. Cross-sectionally ranked for comparability.

**Metrics:**

| Metric | Value |
|--------|-------|
| Excess AAR (vs ^GSPC, net of 1bp cost) | -7.02% |
| Excess Sharpe | -0.74 |
| Excess MDD | -22.12% |
| Strategy AAR (net) | +13.57% |
| Strategy AAR (gross, no cost) | +13.85% |
| Strategy Sharpe (net) | +0.88 |
| Strategy MDD | -18.53% |
| Benchmark (^GSPC) AAR | +21.79% |
| Annual cost drag | +0.25% |
| Avg daily turnover | +20.06% |
| IC mean | -0.0027 |
| IC std | +0.1091 |
| IC IR (annualized) | -0.40 |
| Rank IC mean | +0.0077 |
| Rank IC std | +0.0997 |
| Rank IC IR (annualized) | +1.22 |

### Idio_Momentum_Sharpe_63D

- **factor_id:** `b9b73647bf2b249b`
- **trajectory:** `6db6ae05064c`
- **created:** 2026-05-13T21:43:33 (2023-2026 test regime)
- **phase:** original, round 0
- **expression:** `TS_SUM(REGRESI($return, MEAN($return), 252), 63) / (TS_STD(REGRESI($return, MEAN($return), 252), 21) + 1e-8)`

**What it does:**

Approximates the idiosyncratic momentum Sharpe ratio by regressing stock returns against the cross-sectional mean return (market proxy) over a 252-day window to extract residuals, then computing the ratio of the 63-day cumulative residual return to the 21-day rolling standard deviation of those residuals. Higher values indicate persistent stock-specific outperformance relative to idiosyncratic volatility.

**Metrics:**

| Metric | Value |
|--------|-------|
| Excess AAR (vs ^GSPC, net of 1bp cost) | -7.72% |
| Excess Sharpe | -0.86 |
| Excess MDD | -25.57% |
| Strategy AAR (net) | +12.49% |
| Strategy AAR (gross, no cost) | +12.77% |
| Strategy Sharpe (net) | +0.78 |
| Strategy MDD | -21.29% |
| Benchmark (^GSPC) AAR | +21.79% |
| Annual cost drag | +0.25% |
| Avg daily turnover | +20.06% |
| IC mean | +0.0004 |
| IC std | +0.1165 |
| IC IR (annualized) | +0.06 |
| Rank IC mean | +0.0119 |
| Rank IC std | +0.1031 |
| Rank IC IR (annualized) | +1.83 |

### Idio_Momentum_Raw_63D

- **factor_id:** `d4db235d619bef22`
- **trajectory:** `6db6ae05064c`
- **created:** 2026-05-13T21:43:33 (2023-2026 test regime)
- **phase:** original, round 0
- **expression:** `RANK(TS_SUM(REGRESI($return, MEAN($return), 126), 63))`

**What it does:**

Computes the cumulative idiosyncratic return over a 63-day window, where idiosyncratic return is the residual from regressing stock return on the cross-sectional equal-weighted market return over a 126-day window. This captures medium-term stock-specific momentum without volatility normalization, serving as a simpler baseline.

**Metrics:**

| Metric | Value |
|--------|-------|
| Excess AAR (vs ^GSPC, net of 1bp cost) | -7.72% |
| Excess Sharpe | -0.86 |
| Excess MDD | -25.57% |
| Strategy AAR (net) | +12.49% |
| Strategy AAR (gross, no cost) | +12.77% |
| Strategy Sharpe (net) | +0.78 |
| Strategy MDD | -21.29% |
| Benchmark (^GSPC) AAR | +21.79% |
| Annual cost drag | +0.25% |
| Avg daily turnover | +20.06% |
| IC mean | +0.0004 |
| IC std | +0.1165 |
| IC IR (annualized) | +0.06 |
| Rank IC mean | +0.0119 |
| Rank IC std | +0.1031 |
| Rank IC IR (annualized) | +1.83 |

### Idio_Vol_Adjusted_Return_21D

- **factor_id:** `dbb382abd243ff90`
- **trajectory:** `6db6ae05064c`
- **created:** 2026-05-13T21:43:33 (2023-2026 test regime)
- **phase:** original, round 0
- **expression:** `TS_SUM(REGRESI($return, MEAN($return), 63), 21) / (TS_STD(REGRESI($return, MEAN($return), 63), 10) + 1e-8)`

**What it does:**

Computes a short-term idiosyncratic Sharpe-like score using a 21-day cumulative residual return normalized by the 10-day rolling standard deviation of residuals. The residual is extracted by regressing stock returns on the cross-sectional mean return over a 63-day window, targeting shorter-horizon idiosyncratic momentum.

**Metrics:**

| Metric | Value |
|--------|-------|
| Excess AAR (vs ^GSPC, net of 1bp cost) | -7.72% |
| Excess Sharpe | -0.86 |
| Excess MDD | -25.57% |
| Strategy AAR (net) | +12.49% |
| Strategy AAR (gross, no cost) | +12.77% |
| Strategy Sharpe (net) | +0.78 |
| Strategy MDD | -21.29% |
| Benchmark (^GSPC) AAR | +21.79% |
| Annual cost drag | +0.25% |
| Avg daily turnover | +20.06% |
| IC mean | +0.0004 |
| IC std | +0.1165 |
| IC IR (annualized) | +0.06 |
| Rank IC mean | +0.0119 |
| Rank IC std | +0.1031 |
| Rank IC IR (annualized) | +1.83 |

### Price_Volume_Divergence_15_60

- **factor_id:** `aba7da443af92621`
- **trajectory:** `c0367f047704`
- **created:** 2026-05-13T20:51:47 (2023-2026 test regime)
- **phase:** mutation, round 1
- **expression:** `RANK(TS_ZSCORE($close, 15) * TS_MEAN($volume, 60) / (TS_MEAN($volume, 15) + 1e-8))`

**What it does:**

Captures institutional accumulation/distribution signals by combining 15-day normalized price momentum with the inverse of the short-term to long-term volume ratio (15-day vs 60-day). When price drifts upward on contracting volume, the score is large positive; downward drift on contracting volume yields large negative score. Cross-sectionally ranked for long/short signals.

**Metrics:**

| Metric | Value |
|--------|-------|
| Excess AAR (vs ^GSPC, net of 1bp cost) | -7.94% |
| Excess Sharpe | -0.72 |
| Excess MDD | -25.18% |
| Strategy AAR (net) | +12.47% |
| Strategy AAR (gross, no cost) | +12.75% |
| Strategy Sharpe (net) | +0.79 |
| Strategy MDD | -22.56% |
| Benchmark (^GSPC) AAR | +21.79% |
| Annual cost drag | +0.25% |
| Avg daily turnover | +20.18% |
| IC mean | -0.0023 |
| IC std | +0.1116 |
| IC IR (annualized) | -0.33 |
| Rank IC mean | +0.0066 |
| Rank IC std | +0.1108 |
| Rank IC IR (annualized) | +0.94 |

### Momentum_VolRatio_Divergence_15D

- **factor_id:** `4941d9afd5e41df2`
- **trajectory:** `c0367f047704`
- **created:** 2026-05-13T20:51:47 (2023-2026 test regime)
- **phase:** mutation, round 1
- **expression:** `ZSCORE(DELTA($close, 15) / ($close + 1e-8) * TS_MEAN($volume, 60) / (TS_MEAN($volume, 15) + 1e-8))`

**What it does:**

Computes the 15-day cumulative return as a momentum proxy and multiplies by the inverse of the 15-day-to-60-day volume ratio. This captures the price-volume divergence: strong momentum on low relative volume signals institutional accumulation, predicting continuation. Cross-sectionally z-scored for comparability.

**Metrics:**

| Metric | Value |
|--------|-------|
| Excess AAR (vs ^GSPC, net of 1bp cost) | -7.94% |
| Excess Sharpe | -0.72 |
| Excess MDD | -25.18% |
| Strategy AAR (net) | +12.47% |
| Strategy AAR (gross, no cost) | +12.75% |
| Strategy Sharpe (net) | +0.79 |
| Strategy MDD | -22.56% |
| Benchmark (^GSPC) AAR | +21.79% |
| Annual cost drag | +0.25% |
| Avg daily turnover | +20.18% |
| IC mean | -0.0023 |
| IC std | +0.1116 |
| IC IR (annualized) | -0.33 |
| Rank IC mean | +0.0066 |
| Rank IC std | +0.1108 |
| Rank IC IR (annualized) | +0.94 |

### Return_VolSlope_Divergence_15D

- **factor_id:** `2b9deec2919d2213`
- **trajectory:** `c0367f047704`
- **created:** 2026-05-13T20:51:47 (2023-2026 test regime)
- **phase:** mutation, round 1
- **expression:** `RANK(TS_SUM($return, 15) * (-REGBETA($volume, SEQUENCE(15), 15)))`

**What it does:**

Measures the divergence between 15-day cumulative return (sum of daily returns) and the trend in volume (regression slope of volume over 15 days). When returns accumulate positively while volume is declining (negative slope), institutions are quietly accumulating. The factor is cross-sectionally ranked.

**Metrics:**

| Metric | Value |
|--------|-------|
| Excess AAR (vs ^GSPC, net of 1bp cost) | -7.94% |
| Excess Sharpe | -0.72 |
| Excess MDD | -25.18% |
| Strategy AAR (net) | +12.47% |
| Strategy AAR (gross, no cost) | +12.75% |
| Strategy Sharpe (net) | +0.79 |
| Strategy MDD | -22.56% |
| Benchmark (^GSPC) AAR | +21.79% |
| Annual cost drag | +0.25% |
| Avg daily turnover | +20.18% |
| IC mean | -0.0023 |
| IC std | +0.1116 |
| IC IR (annualized) | -0.33 |
| Rank IC mean | +0.0066 |
| Rank IC std | +0.1108 |
| Rank IC IR (annualized) | +0.94 |

### Excess_Return_Momentum_20D

- **factor_id:** `b817e7d109729d6d`
- **trajectory:** `28a9610fbb11`
- **created:** 2026-05-13T21:25:15 (2023-2026 test regime)
- **phase:** mutation, round 3
- **expression:** `ZSCORE(TS_SUM($return, 20) - TS_SUM(MEDIAN($return), 20))`

**What it does:**

Captures the 20-day cumulative excess return of a stock relative to the cross-sectional median return, serving as a proxy for implied earnings revision momentum. Stocks with sustained outperformance over 20 days are likely experiencing fundamental re-ratings that will continue to drift.

**Metrics:**

| Metric | Value |
|--------|-------|
| Excess AAR (vs ^GSPC, net of 1bp cost) | -8.06% |
| Excess Sharpe | -0.81 |
| Excess MDD | -24.83% |
| Strategy AAR (net) | +12.49% |
| Strategy AAR (gross, no cost) | +12.78% |
| Strategy Sharpe (net) | +0.85 |
| Strategy MDD | -15.74% |
| Benchmark (^GSPC) AAR | +21.79% |
| Annual cost drag | +0.25% |
| Avg daily turnover | +19.94% |
| IC mean | -0.0012 |
| IC std | +0.1125 |
| IC IR (annualized) | -0.17 |
| Rank IC mean | +0.0071 |
| Rank IC std | +0.0983 |
| Rank IC IR (annualized) | +1.15 |

### Revision_Velocity_Signal_5D_10D

- **factor_id:** `805caa85aba9ade2`
- **trajectory:** `28a9610fbb11`
- **created:** 2026-05-13T21:25:15 (2023-2026 test regime)
- **phase:** mutation, round 3
- **expression:** `ZSCORE(TS_SUM($return - MEDIAN($return), 5) - TS_SUM($return - MEDIAN($return), 10) / 2)`

**What it does:**

Measures the acceleration of a stock's excess return over the cross-sectional median, computed as the difference between 5-day and half of 10-day excess cumulative returns. Positive values indicate accelerating outperformance consistent with cascading analyst estimate revisions.

**Metrics:**

| Metric | Value |
|--------|-------|
| Excess AAR (vs ^GSPC, net of 1bp cost) | -8.06% |
| Excess Sharpe | -0.81 |
| Excess MDD | -24.83% |
| Strategy AAR (net) | +12.49% |
| Strategy AAR (gross, no cost) | +12.78% |
| Strategy Sharpe (net) | +0.85 |
| Strategy MDD | -15.74% |
| Benchmark (^GSPC) AAR | +21.79% |
| Annual cost drag | +0.25% |
| Avg daily turnover | +19.94% |
| IC mean | -0.0012 |
| IC std | +0.1125 |
| IC IR (annualized) | -0.17 |
| Rank IC mean | +0.0071 |
| Rank IC std | +0.0983 |
| Rank IC IR (annualized) | +1.15 |

### Momentum_Level_Velocity_Combined_20D

- **factor_id:** `0b8f0fa0b624f110`
- **trajectory:** `28a9610fbb11`
- **created:** 2026-05-13T21:25:15 (2023-2026 test regime)
- **phase:** mutation, round 3
- **expression:** `ZSCORE(TS_SUM($return - MEDIAN($return), 20) * SIGN(TS_SUM($return - MEDIAN($return), 5) - TS_SUM($return - MEDIAN($return), 10) / 2))`

**What it does:**

Combines the 20-day excess return momentum level with the sign of the 5-day acceleration term, capturing both the magnitude and direction of implied fundamental re-rating. This factor targets sustained 20-60 day price drift driven by analyst estimate revision cascades.

**Metrics:**

| Metric | Value |
|--------|-------|
| Excess AAR (vs ^GSPC, net of 1bp cost) | -8.06% |
| Excess Sharpe | -0.81 |
| Excess MDD | -24.83% |
| Strategy AAR (net) | +12.49% |
| Strategy AAR (gross, no cost) | +12.78% |
| Strategy Sharpe (net) | +0.85 |
| Strategy MDD | -15.74% |
| Benchmark (^GSPC) AAR | +21.79% |
| Annual cost drag | +0.25% |
| Avg daily turnover | +19.94% |
| IC mean | -0.0012 |
| IC std | +0.1125 |
| IC IR (annualized) | -0.17 |
| Rank IC mean | +0.0071 |
| Rank IC std | +0.0983 |
| Rank IC IR (annualized) | +1.15 |

### Idiosyncratic_Momentum_63D

- **factor_id:** `530667b54863987d`
- **trajectory:** `f03f560854f4`
- **created:** 2026-05-13T22:13:37 (2023-2026 test regime)
- **phase:** crossover, round 2
- **expression:** `RANK(TS_SUM(REGRESI($return, SEQUENCE(63), 63), 63))`

**What it does:**

Captures 63-day idiosyncratic momentum by computing the residual of stock returns regressed on a time sequence (proxy for systematic trend removal), then summing residuals over 63 days and cross-sectionally ranking. This approximates firm-specific return persistence after removing linear time trends.

**Metrics:**

| Metric | Value |
|--------|-------|
| Excess AAR (vs ^GSPC, net of 1bp cost) | -8.17% |
| Excess Sharpe | -0.83 |
| Excess MDD | -26.14% |
| Strategy AAR (net) | +12.23% |
| Strategy AAR (gross, no cost) | +12.51% |
| Strategy Sharpe (net) | +0.81 |
| Strategy MDD | -19.60% |
| Benchmark (^GSPC) AAR | +21.79% |
| Annual cost drag | +0.25% |
| Avg daily turnover | +20.15% |
| IC mean | -0.0042 |
| IC std | +0.1034 |
| IC IR (annualized) | -0.64 |
| Rank IC mean | +0.0053 |
| Rank IC std | +0.0942 |
| Rank IC IR (annualized) | +0.90 |

### Intraday_BuyPressure_10D

- **factor_id:** `b09883c14520bc2f`
- **trajectory:** `f03f560854f4`
- **created:** 2026-05-13T22:13:37 (2023-2026 test regime)
- **phase:** crossover, round 2
- **expression:** `RANK(COUNT((($close - $low) / ($high - $low + 1e-8) > 0.5) && ($volume > TS_MEDIAN($volume, 10)), 10))`

**What it does:**

Measures intraday buying pressure over 10 days by counting days where the close price is in the upper half of the high-low range (close position > 0.5) AND volume exceeds the 10-day median volume, then cross-sectionally ranking the result.

**Metrics:**

| Metric | Value |
|--------|-------|
| Excess AAR (vs ^GSPC, net of 1bp cost) | -8.17% |
| Excess Sharpe | -0.83 |
| Excess MDD | -26.14% |
| Strategy AAR (net) | +12.23% |
| Strategy AAR (gross, no cost) | +12.51% |
| Strategy Sharpe (net) | +0.81 |
| Strategy MDD | -19.60% |
| Benchmark (^GSPC) AAR | +21.79% |
| Annual cost drag | +0.25% |
| Avg daily turnover | +20.15% |
| IC mean | -0.0042 |
| IC std | +0.1034 |
| IC IR (annualized) | -0.64 |
| Rank IC mean | +0.0053 |
| Rank IC std | +0.0942 |
| Rank IC IR (annualized) | +0.90 |

### Composite_IdioBuy_Factor

- **factor_id:** `89491b625f09c82d`
- **trajectory:** `f03f560854f4`
- **created:** 2026-05-13T22:13:37 (2023-2026 test regime)
- **phase:** crossover, round 2
- **expression:** `ZSCORE(RANK(TS_SUM(REGRESI($return, SEQUENCE(63), 63), 63)) * RANK(COUNT((($close - $low) / ($high - $low + 1e-8) > 0.5) && ($volume > TS_MEDIAN($volume, 10)), 10)))`

**What it does:**

Composite factor combining idiosyncratic momentum (63-day residual returns z-scored cross-sectionally) and intraday buying pressure (10-day count of high close position on above-median volume days, ranked). The product of their cross-sectional ranks is z-scored to create a dual-gating signal that only surfaces stocks with both multi-week alpha trends and active intraday demand.

**Metrics:**

| Metric | Value |
|--------|-------|
| Excess AAR (vs ^GSPC, net of 1bp cost) | -8.17% |
| Excess Sharpe | -0.83 |
| Excess MDD | -26.14% |
| Strategy AAR (net) | +12.23% |
| Strategy AAR (gross, no cost) | +12.51% |
| Strategy Sharpe (net) | +0.81 |
| Strategy MDD | -19.60% |
| Benchmark (^GSPC) AAR | +21.79% |
| Annual cost drag | +0.25% |
| Avg daily turnover | +20.15% |
| IC mean | -0.0042 |
| IC std | +0.1034 |
| IC IR (annualized) | -0.64 |
| Rank IC mean | +0.0053 |
| Rank IC std | +0.0942 |
| Rank IC IR (annualized) | +0.90 |

### CLR_Expansion_Signal_20D

- **factor_id:** `3d0b781eafadf3df`
- **trajectory:** `7817d8e92f81`
- **created:** 2026-05-13T17:51:11 (2019-2020 test regime)
- **phase:** mutation, round 1
- **expression:** `RANK(TS_RANK(($high - $low) / ($close + 1e-8), 20) * (($close - $low) / ($high - $low + 1e-8) - 0.5))`

**What it does:**

Captures the close location ratio signal on range expansion days following compression. The normalized range (high-low)/close is compared to its 20-day quantile to detect expansion, then multiplied by the centered close location ratio (CLR - 0.5) to produce a directional signal. Cross-sectional ranking normalizes across stocks.

**Metrics:**

| Metric | Value |
|--------|-------|
| Excess AAR (vs ^GSPC, net of 1bp cost) | -8.26% |
| Excess Sharpe | -1.03 |
| Excess MDD | -21.86% |
| Strategy AAR (net) | +11.16% |
| Strategy AAR (gross, no cost) | +13.74% |
| Strategy Sharpe (net) | +0.54 |
| Strategy MDD | -38.24% |
| Benchmark (^GSPC) AAR | +20.56% |
| Annual cost drag | +2.30% |
| Avg daily turnover | +9.21% |
| IC mean | +0.0055 |
| IC std | +0.0712 |
| IC IR (annualized) | +1.22 |
| Rank IC mean | +0.0081 |
| Rank IC std | +0.0802 |
| Rank IC IR (annualized) | +1.59 |

### Range_Compression_Streak_20D

- **factor_id:** `e9b92aab1fc1d108`
- **trajectory:** `7817d8e92f81`
- **created:** 2026-05-13T17:51:11 (2019-2020 test regime)
- **phase:** mutation, round 1
- **expression:** `RANK(COUNT(($high - $low) / ($close + 1e-8) < TS_QUANTILE(($high - $low) / ($close + 1e-8), 20, 0.2), 10))`

**What it does:**

Measures the number of consecutive days where the normalized daily range falls below its 20-day 20th percentile, capturing the compression streak length. A higher count indicates deeper consolidation, which primes the stock for a breakout.

**Metrics:**

| Metric | Value |
|--------|-------|
| Excess AAR (vs ^GSPC, net of 1bp cost) | -8.26% |
| Excess Sharpe | -1.03 |
| Excess MDD | -21.86% |
| Strategy AAR (net) | +11.16% |
| Strategy AAR (gross, no cost) | +13.74% |
| Strategy Sharpe (net) | +0.54 |
| Strategy MDD | -38.24% |
| Benchmark (^GSPC) AAR | +20.56% |
| Annual cost drag | +2.30% |
| Avg daily turnover | +9.21% |
| IC mean | +0.0055 |
| IC std | +0.0712 |
| IC IR (annualized) | +1.22 |
| Rank IC mean | +0.0081 |
| Rank IC std | +0.0802 |
| Rank IC IR (annualized) | +1.59 |

### Breakout_Direction_Score_20D

- **factor_id:** `4df6e6e87472ace1`
- **trajectory:** `7817d8e92f81`
- **created:** 2026-05-13T17:51:11 (2019-2020 test regime)
- **phase:** mutation, round 1
- **expression:** `RANK((($high - $low) / ($close + 1e-8) - TS_MEDIAN(($high - $low) / ($close + 1e-8), 20)) * (($close - $low) / ($high - $low + 1e-8) - 0.5))`

**What it does:**

Combines the magnitude of range expansion relative to recent median range with the directional close location ratio. When today's normalized range exceeds the 20-day median, the CLR signal is amplified, giving a directional breakout score. Cross-sectional rank normalizes the signal.

**Metrics:**

| Metric | Value |
|--------|-------|
| Excess AAR (vs ^GSPC, net of 1bp cost) | -8.26% |
| Excess Sharpe | -1.03 |
| Excess MDD | -21.86% |
| Strategy AAR (net) | +11.16% |
| Strategy AAR (gross, no cost) | +13.74% |
| Strategy Sharpe (net) | +0.54 |
| Strategy MDD | -38.24% |
| Benchmark (^GSPC) AAR | +20.56% |
| Annual cost drag | +2.30% |
| Avg daily turnover | +9.21% |
| IC mean | +0.0055 |
| IC std | +0.0712 |
| IC IR (annualized) | +1.22 |
| Rank IC mean | +0.0081 |
| Rank IC std | +0.0802 |
| Rank IC IR (annualized) | +1.59 |

### MeanReversion_AutoCorr_Var_Factor

- **factor_id:** `48e1df93ad132bea`
- **trajectory:** `3146a10f14da`
- **created:** 2026-05-13T17:52:09 (2019-2020 test regime)
- **phase:** original, round 0
- **expression:** `RANK(-TS_CORR(TS_SUM($return, 21), DELAY(TS_SUM($return, 21), 252), 252) * TS_SUM(POW($return, 2), 252))`

**What it does:**

Approximates the product of negative 12-month lag autocorrelation and trailing 12-month realized variance. The 12-month lag autocorrelation is proxied by the correlation between current monthly-aggregated returns (21-day sum) and the same quantity lagged by 252 days. Realized variance is the sum of squared daily returns over 252 days. Higher values indicate stronger mean-reversion candidates.

**Metrics:**

| Metric | Value |
|--------|-------|
| Excess AAR (vs ^GSPC, net of 1bp cost) | -8.26% |
| Excess Sharpe | -1.03 |
| Excess MDD | -21.86% |
| Strategy AAR (net) | +11.16% |
| Strategy AAR (gross, no cost) | +13.74% |
| Strategy Sharpe (net) | +0.54 |
| Strategy MDD | -38.24% |
| Benchmark (^GSPC) AAR | +20.56% |
| Annual cost drag | +2.30% |
| Avg daily turnover | +9.21% |
| IC mean | +0.0055 |
| IC std | +0.0712 |
| IC IR (annualized) | +1.22 |
| Rank IC mean | +0.0081 |
| Rank IC std | +0.0802 |
| Rank IC IR (annualized) | +1.59 |

### RealizedVar_12M_Factor

- **factor_id:** `c90c971c770897fe`
- **trajectory:** `3146a10f14da`
- **created:** 2026-05-13T17:52:09 (2019-2020 test regime)
- **phase:** original, round 0
- **expression:** `RANK(TS_SUM(POW($return, 2), 252))`

**What it does:**

Trailing 12-month realized variance computed as the sum of squared daily returns over 252 trading days, cross-sectionally ranked. This captures the variance component of the mean-reversion hypothesis, identifying high-volatility stocks more susceptible to sentiment-driven mispricing.

**Metrics:**

| Metric | Value |
|--------|-------|
| Excess AAR (vs ^GSPC, net of 1bp cost) | -8.26% |
| Excess Sharpe | -1.03 |
| Excess MDD | -21.86% |
| Strategy AAR (net) | +11.16% |
| Strategy AAR (gross, no cost) | +13.74% |
| Strategy Sharpe (net) | +0.54 |
| Strategy MDD | -38.24% |
| Benchmark (^GSPC) AAR | +20.56% |
| Annual cost drag | +2.30% |
| Avg daily turnover | +9.21% |
| IC mean | +0.0055 |
| IC std | +0.0712 |
| IC IR (annualized) | +1.22 |
| Rank IC mean | +0.0081 |
| Rank IC std | +0.0802 |
| Rank IC IR (annualized) | +1.59 |

### NegAutoCorr_12M_Factor

- **factor_id:** `3551da92a7fbd6af`
- **trajectory:** `3146a10f14da`
- **created:** 2026-05-13T17:52:09 (2019-2020 test regime)
- **phase:** original, round 0
- **expression:** `RANK(-TS_CORR(TS_SUM($return, 21), DELAY(TS_SUM($return, 21), 252), 252))`

**What it does:**

Approximates the negative 12-month lag autocorrelation of monthly returns using a rolling 252-day window. Monthly returns are proxied by 21-day cumulative returns. Negative autocorrelation at the annual lag indicates annual-cycle mean-reversion tendency. Cross-sectionally ranked so higher values correspond to more negative autocorrelation.

**Metrics:**

| Metric | Value |
|--------|-------|
| Excess AAR (vs ^GSPC, net of 1bp cost) | -8.26% |
| Excess Sharpe | -1.03 |
| Excess MDD | -21.86% |
| Strategy AAR (net) | +11.16% |
| Strategy AAR (gross, no cost) | +13.74% |
| Strategy Sharpe (net) | +0.54 |
| Strategy MDD | -38.24% |
| Benchmark (^GSPC) AAR | +20.56% |
| Annual cost drag | +2.30% |
| Avg daily turnover | +9.21% |
| IC mean | +0.0055 |
| IC std | +0.0712 |
| IC IR (annualized) | +1.22 |
| Rank IC mean | +0.0081 |
| Rank IC std | +0.0802 |
| Rank IC IR (annualized) | +1.59 |

### Revision_Momentum_20D

- **factor_id:** `6779f7718a580e8f`
- **trajectory:** `c7d0e8f34441`
- **created:** 2026-05-13T18:57:34 (2023-2026 test regime)
- **phase:** mutation, round 3
- **expression:** `RANK(TS_ZSCORE($return - MEAN($return), 20))`

**What it does:**

Proxy for earnings revision momentum using 20-day rolling z-score of daily returns relative to cross-sectional peers. Stocks with returns consistently above cross-sectional mean over 20 days proxy for upward analyst estimate revisions, capturing institutional accumulation ahead of broader market recognition.

**Metrics:**

| Metric | Value |
|--------|-------|
| Excess AAR (vs ^GSPC, net of 1bp cost) | -8.97% |
| Excess Sharpe | -0.90 |
| Excess MDD | -27.47% |
| Strategy AAR (net) | +11.19% |
| Strategy AAR (gross, no cost) | +11.47% |
| Strategy Sharpe (net) | +0.73 |
| Strategy MDD | -18.33% |
| Benchmark (^GSPC) AAR | +21.79% |
| Annual cost drag | +0.25% |
| Avg daily turnover | +20.00% |
| IC mean | -0.0019 |
| IC std | +0.1139 |
| IC IR (annualized) | -0.26 |
| Rank IC mean | +0.0074 |
| Rank IC std | +0.0987 |
| Rank IC IR (annualized) | +1.18 |

### Dispersion_Compression_Ratio_5_60

- **factor_id:** `07e684a3fa2b14d2`
- **trajectory:** `c7d0e8f34441`
- **created:** 2026-05-13T18:57:34 (2023-2026 test regime)
- **phase:** mutation, round 3
- **expression:** `RANK(TS_MEAN(STD($return), 60) / (TS_MEAN(STD($return), 5) + 1e-8))`

**What it does:**

Proxy for analyst forecast dispersion compression. Computes the ratio of short-term (5-day) cross-sectional return dispersion to long-term (60-day) cross-sectional return dispersion. Values below 1.0 indicate that uncertainty is compressing relative to baseline, signaling information crystallization. Factor is inverted so that higher values correspond to more compression (better signal).

**Metrics:**

| Metric | Value |
|--------|-------|
| Excess AAR (vs ^GSPC, net of 1bp cost) | -8.97% |
| Excess Sharpe | -0.90 |
| Excess MDD | -27.47% |
| Strategy AAR (net) | +11.19% |
| Strategy AAR (gross, no cost) | +11.47% |
| Strategy Sharpe (net) | +0.73 |
| Strategy MDD | -18.33% |
| Benchmark (^GSPC) AAR | +21.79% |
| Annual cost drag | +0.25% |
| Avg daily turnover | +20.00% |
| IC mean | -0.0019 |
| IC std | +0.1139 |
| IC IR (annualized) | -0.26 |
| Rank IC mean | +0.0074 |
| Rank IC std | +0.0987 |
| Rank IC IR (annualized) | +1.18 |

### Info_Crystallization_Composite

- **factor_id:** `108c9520cefc5ecb`
- **trajectory:** `c7d0e8f34441`
- **created:** 2026-05-13T18:57:34 (2023-2026 test regime)
- **phase:** mutation, round 3
- **expression:** `RANK(TS_ZSCORE($return - MEAN($return), 20)) * RANK(TS_MEAN(STD($return), 20) / (TS_MEAN(STD($return), 5) + 1e-8))`

**What it does:**

Composite factor combining revision momentum and dispersion compression signals. The 20-day return z-score relative to cross-sectional peers is multiplied by the inverse of the 5-to-20-day dispersion ratio, capturing stocks where price momentum is accelerating while cross-sectional uncertainty is simultaneously compressing — the information crystallization effect.

**Metrics:**

| Metric | Value |
|--------|-------|
| Excess AAR (vs ^GSPC, net of 1bp cost) | -8.97% |
| Excess Sharpe | -0.90 |
| Excess MDD | -27.47% |
| Strategy AAR (net) | +11.19% |
| Strategy AAR (gross, no cost) | +11.47% |
| Strategy Sharpe (net) | +0.73 |
| Strategy MDD | -18.33% |
| Benchmark (^GSPC) AAR | +21.79% |
| Annual cost drag | +0.25% |
| Avg daily turnover | +20.00% |
| IC mean | -0.0019 |
| IC std | +0.1139 |
| IC IR (annualized) | -0.26 |
| Rank IC mean | +0.0074 |
| Rank IC std | +0.0987 |
| Rank IC IR (annualized) | +1.18 |

### ATR_Spike_Reversion_Factor

- **factor_id:** `e8a8705196695e1e`
- **trajectory:** `7483258ec7a4`
- **created:** 2026-05-13T20:29:26 (2023-2026 test regime)
- **phase:** original, round 0
- **expression:** `(-1 * SIGN($return) * ($high - $low) / (TS_MEAN($high - $low, 10) + 1e-8)) * (($high - $low) / (TS_MEAN($high - $low, 10) + 1e-8) > 2.0 ? 1 : 0) * (DELAY($high - $low, 1) / (DELAY(TS_MEAN($high - $low, 10), 1) + 1e-8) < 0.5 ? 1 : 0)`

**What it does:**

Captures mean reversion signal following a volatility expansion spike after compression. Computes the 10-day ATR using high-low range as proxy, then identifies when today's range is large relative to recent ATR (expansion) while yesterday's was small (compression). Returns a signed, magnitude-weighted reversion signal.

**Metrics:**

| Metric | Value |
|--------|-------|
| Excess AAR (vs ^GSPC, net of 1bp cost) | -9.00% |
| Excess Sharpe | -1.00 |
| Excess MDD | -29.81% |
| Strategy AAR (net) | +11.48% |
| Strategy AAR (gross, no cost) | +11.76% |
| Strategy Sharpe (net) | +0.86 |
| Strategy MDD | -18.03% |
| Benchmark (^GSPC) AAR | +21.79% |
| Annual cost drag | +0.25% |
| Avg daily turnover | +20.00% |
| IC mean | -0.0013 |
| IC std | +0.0979 |
| IC IR (annualized) | -0.21 |
| Rank IC mean | +0.0065 |
| Rank IC std | +0.0955 |
| Rank IC IR (annualized) | +1.08 |

### Range_Compression_Expansion_Signal

- **factor_id:** `0bc65eb95c7cb869`
- **trajectory:** `7483258ec7a4`
- **created:** 2026-05-13T20:29:26 (2023-2026 test regime)
- **phase:** original, round 0
- **expression:** `(-1 * SIGN($return) * TS_ZSCORE(($high - $low) / (TS_MEAN($high - $low, 10) + 1e-8), 20)) * (($high - $low) / (TS_MEAN($high - $low, 10) + 1e-8) > 2.0 ? 1 : 0) * (DELAY($high - $low, 1) / (DELAY(TS_MEAN($high - $low, 10), 1) + 1e-8) < 0.5 ? 1 : 0)`

**What it does:**

Measures the ratio of current day's high-low range to its 10-day rolling mean, then applies a sign based on the return direction to create a mean-reversion signal. Uses the lagged ratio to detect prior compression, creating a binary-weighted factor that activates only during expansion-after-compression events.

**Metrics:**

| Metric | Value |
|--------|-------|
| Excess AAR (vs ^GSPC, net of 1bp cost) | -9.00% |
| Excess Sharpe | -1.00 |
| Excess MDD | -29.81% |
| Strategy AAR (net) | +11.48% |
| Strategy AAR (gross, no cost) | +11.76% |
| Strategy Sharpe (net) | +0.86 |
| Strategy MDD | -18.03% |
| Benchmark (^GSPC) AAR | +21.79% |
| Annual cost drag | +0.25% |
| Avg daily turnover | +20.00% |
| IC mean | -0.0013 |
| IC std | +0.0979 |
| IC IR (annualized) | -0.21 |
| Rank IC mean | +0.0065 |
| Rank IC std | +0.0955 |
| Rank IC IR (annualized) | +1.08 |

### Volatility_Regime_Reversion_Factor

- **factor_id:** `34832e92ddbc4b85`
- **trajectory:** `7483258ec7a4`
- **created:** 2026-05-13T20:29:26 (2023-2026 test regime)
- **phase:** original, round 0
- **expression:** `-1 * SIGN($return) * DELTA(($high - $low) / (TS_MEAN($high - $low, 10) + 1e-8), 1) * (($high - $low) / (TS_MEAN($high - $low, 10) + 1e-8) > 2.0 ? 1 : 0)`

**What it does:**

Identifies volatility regime transitions from compression to expansion using a 10-day rolling ATR proxy, and encodes the expected mean-reversion direction. The factor uses the signed return on the expansion day multiplied by the range-to-ATR ratio delta (today minus yesterday) to capture the abruptness of the regime shift.

**Metrics:**

| Metric | Value |
|--------|-------|
| Excess AAR (vs ^GSPC, net of 1bp cost) | -9.00% |
| Excess Sharpe | -1.00 |
| Excess MDD | -29.81% |
| Strategy AAR (net) | +11.48% |
| Strategy AAR (gross, no cost) | +11.76% |
| Strategy Sharpe (net) | +0.86 |
| Strategy MDD | -18.03% |
| Benchmark (^GSPC) AAR | +21.79% |
| Annual cost drag | +0.25% |
| Avg daily turnover | +20.00% |
| IC mean | -0.0013 |
| IC std | +0.0979 |
| IC IR (annualized) | -0.21 |
| Rank IC mean | +0.0065 |
| Rank IC std | +0.0955 |
| Rank IC IR (annualized) | +1.08 |

### Intraday_Range_Position_VW_10D

- **factor_id:** `0e8405f86a9e5849`
- **trajectory:** `217679f93820`
- **created:** 2026-05-13T22:02:20 (2023-2026 test regime)
- **phase:** mutation, round 1
- **expression:** `RANK(TS_MEAN((($close - $low) / ($high - $low + 1e-8)) * (($volume > TS_MEDIAN($volume, 20)) ? 1.5 : 1.0), 10))`

**What it does:**

Volume-weighted intraday range position aggregated over 10 days. For each day, computes the normalized close position within the daily high-low range, then amplifies by 1.5 when volume exceeds its 20-day median, and 1.0 otherwise. The 10-day rolling mean of these weighted scores is then cross-sectionally ranked to capture persistent intraday buying accumulation.

**Metrics:**

| Metric | Value |
|--------|-------|
| Excess AAR (vs ^GSPC, net of 1bp cost) | -9.35% |
| Excess Sharpe | -0.93 |
| Excess MDD | -28.21% |
| Strategy AAR (net) | +11.08% |
| Strategy AAR (gross, no cost) | +11.36% |
| Strategy Sharpe (net) | +0.81 |
| Strategy MDD | -16.60% |
| Benchmark (^GSPC) AAR | +21.79% |
| Annual cost drag | +0.25% |
| Avg daily turnover | +20.15% |
| IC mean | -0.0047 |
| IC std | +0.1041 |
| IC IR (annualized) | -0.72 |
| Rank IC mean | +0.0045 |
| Rank IC std | +0.0974 |
| Rank IC IR (annualized) | +0.74 |

### Intraday_BuyPressure_Count_10D

- **factor_id:** `083e65c5aa77f670`
- **trajectory:** `217679f93820`
- **created:** 2026-05-13T22:02:20 (2023-2026 test regime)
- **phase:** mutation, round 1
- **expression:** `RANK(COUNT((($close - $low) / ($high - $low + 1e-8) > 0.5) && ($volume > TS_MEDIAN($volume, 20)), 10))`

**What it does:**

Counts the number of days in the past 10 days where the close is in the upper half of the daily range (range position > 0.5) AND volume exceeds its 20-day median, capturing high-conviction intraday buying sessions. Cross-sectionally ranked to identify stocks with persistent accumulation.

**Metrics:**

| Metric | Value |
|--------|-------|
| Excess AAR (vs ^GSPC, net of 1bp cost) | -9.35% |
| Excess Sharpe | -0.93 |
| Excess MDD | -28.21% |
| Strategy AAR (net) | +11.08% |
| Strategy AAR (gross, no cost) | +11.36% |
| Strategy Sharpe (net) | +0.81 |
| Strategy MDD | -16.60% |
| Benchmark (^GSPC) AAR | +21.79% |
| Annual cost drag | +0.25% |
| Avg daily turnover | +20.15% |
| IC mean | -0.0047 |
| IC std | +0.1041 |
| IC IR (annualized) | -0.72 |
| Rank IC mean | +0.0045 |
| Rank IC std | +0.0974 |
| Rank IC IR (annualized) | +0.74 |

### Intraday_Range_Momentum_Diff_10D

- **factor_id:** `592c326d938f38f4`
- **trajectory:** `217679f93820`
- **created:** 2026-05-13T22:02:20 (2023-2026 test regime)
- **phase:** mutation, round 1
- **expression:** `RANK(TS_MEAN(($close - $low) / ($high - $low + 1e-8), 5) - DELAY(TS_MEAN(($close - $low) / ($high - $low + 1e-8), 5), 5))`

**What it does:**

Measures the difference between the recent 5-day average intraday range position and the prior 5-day average (days 6-10), capturing the trend in intraday buying pressure. A rising trend in close-position-within-range suggests accelerating accumulation. Cross-sectionally ranked for comparability.

**Metrics:**

| Metric | Value |
|--------|-------|
| Excess AAR (vs ^GSPC, net of 1bp cost) | -9.35% |
| Excess Sharpe | -0.93 |
| Excess MDD | -28.21% |
| Strategy AAR (net) | +11.08% |
| Strategy AAR (gross, no cost) | +11.36% |
| Strategy Sharpe (net) | +0.81 |
| Strategy MDD | -16.60% |
| Benchmark (^GSPC) AAR | +21.79% |
| Annual cost drag | +0.25% |
| Avg daily turnover | +20.15% |
| IC mean | -0.0047 |
| IC std | +0.1041 |
| IC IR (annualized) | -0.72 |
| Rank IC mean | +0.0045 |
| Rank IC std | +0.0974 |
| Rank IC IR (annualized) | +0.74 |

### Accrual_Proxy_20_60

- **factor_id:** `8883790d94c78c4d`
- **trajectory:** `a2ae3d822afc`
- **created:** 2026-05-13T20:40:27 (2023-2026 test regime)
- **phase:** mutation, round 1
- **expression:** `RANK(TS_MEAN($close * $volume, 20) / (TS_MEAN($close * $volume, 60) + 1e-8) - 1)`

**What it does:**

Proxies the accrual-to-asset ratio using price-volume product dynamics. A high ratio indicates asset-intensity expansion (accrual build-up, low earnings quality) and should negatively predict 20-60 day forward returns. Constructed as the ratio of 20-day mean dollar volume to 60-day mean dollar volume minus 1, then cross-sectionally ranked.

**Metrics:**

| Metric | Value |
|--------|-------|
| Excess AAR (vs ^GSPC, net of 1bp cost) | -10.05% |
| Excess Sharpe | -0.95 |
| Excess MDD | -30.06% |
| Strategy AAR (net) | +9.81% |
| Strategy AAR (gross, no cost) | +10.08% |
| Strategy Sharpe (net) | +0.64 |
| Strategy MDD | -22.93% |
| Benchmark (^GSPC) AAR | +21.79% |
| Annual cost drag | +0.25% |
| Avg daily turnover | +20.11% |
| IC mean | -0.0019 |
| IC std | +0.1049 |
| IC IR (annualized) | -0.29 |
| Rank IC mean | +0.0067 |
| Rank IC std | +0.0981 |
| Rank IC IR (annualized) | +1.09 |

### Volume_Trend_Accrual_Proxy

- **factor_id:** `aa8d2e4db4af95fe`
- **trajectory:** `a2ae3d822afc`
- **created:** 2026-05-13T20:40:27 (2023-2026 test regime)
- **phase:** mutation, round 1
- **expression:** `RANK((TS_MEAN($volume, 20) - TS_MEAN($volume, 60)) / (TS_STD($volume, 60) + 1e-8))`

**What it does:**

Captures accrual-like asset expansion by measuring the trend in volume relative to its longer-term baseline. Rising volume relative to its 60-day mean, normalized by volatility, proxies for non-cash accrual build-up. High values indicate potential earnings quality deterioration and should negatively predict forward returns.

**Metrics:**

| Metric | Value |
|--------|-------|
| Excess AAR (vs ^GSPC, net of 1bp cost) | -10.05% |
| Excess Sharpe | -0.95 |
| Excess MDD | -30.06% |
| Strategy AAR (net) | +9.81% |
| Strategy AAR (gross, no cost) | +10.08% |
| Strategy Sharpe (net) | +0.64 |
| Strategy MDD | -22.93% |
| Benchmark (^GSPC) AAR | +21.79% |
| Annual cost drag | +0.25% |
| Avg daily turnover | +20.11% |
| IC mean | -0.0019 |
| IC std | +0.1049 |
| IC IR (annualized) | -0.29 |
| Rank IC mean | +0.0067 |
| Rank IC std | +0.0981 |
| Rank IC IR (annualized) | +1.09 |

### Return_Volume_Divergence_Accrual

- **factor_id:** `269ab1f72346229b`
- **trajectory:** `a2ae3d822afc`
- **created:** 2026-05-13T20:40:27 (2023-2026 test regime)
- **phase:** mutation, round 1
- **expression:** `RANK(TS_MEAN($volume, 20) / (TS_MEAN($volume, 60) + 1e-8) - $close / (DELAY($close, 20) + 1e-8))`

**What it does:**

Measures divergence between price return momentum and volume expansion over a 20-day window, normalized by a 60-day baseline. When volume grows faster than returns justify, it suggests accrual-like asset build-up with low earnings quality. The factor is cross-sectionally ranked and expected to negatively predict medium-term returns.

**Metrics:**

| Metric | Value |
|--------|-------|
| Excess AAR (vs ^GSPC, net of 1bp cost) | -10.05% |
| Excess Sharpe | -0.95 |
| Excess MDD | -30.06% |
| Strategy AAR (net) | +9.81% |
| Strategy AAR (gross, no cost) | +10.08% |
| Strategy Sharpe (net) | +0.64 |
| Strategy MDD | -22.93% |
| Benchmark (^GSPC) AAR | +21.79% |
| Annual cost drag | +0.25% |
| Avg daily turnover | +20.11% |
| IC mean | -0.0019 |
| IC std | +0.1049 |
| IC IR (annualized) | -0.29 |
| Rank IC mean | +0.0067 |
| Rank IC std | +0.0981 |
| Rank IC IR (annualized) | +1.09 |

### Intraday_ZScore_3D_63W

- **factor_id:** `2e98257faf49c439`
- **trajectory:** `95c8e990113f`
- **created:** 2026-05-13T18:31:18 (2023-2026 test regime)
- **phase:** original, round 0
- **expression:** `TS_ZSCORE(TS_SUM(($close - $open) / ($open + 1e-8), 3), 63)`

**What it does:**

Computes the 3-day rolling sum of intraday returns (close/open - 1), then z-scores it against the 63-day rolling standard deviation of daily intraday returns. Extreme positive values indicate anomalously large upward intraday moves expected to mean-revert, and extreme negative values indicate anomalously large downward intraday moves expected to bounce. Factor is used as a long-short signal with bottom decile long and top decile short.

**Metrics:**

| Metric | Value |
|--------|-------|
| Excess AAR (vs ^GSPC, net of 1bp cost) | -10.25% |
| Excess Sharpe | -1.00 |
| Excess MDD | -31.15% |
| Strategy AAR (net) | +9.80% |
| Strategy AAR (gross, no cost) | +10.08% |
| Strategy Sharpe (net) | +0.68 |
| Strategy MDD | -19.78% |
| Benchmark (^GSPC) AAR | +21.79% |
| Annual cost drag | +0.25% |
| Avg daily turnover | +20.14% |
| IC mean | -0.0035 |
| IC std | +0.1029 |
| IC IR (annualized) | -0.54 |
| Rank IC mean | +0.0057 |
| Rank IC std | +0.0954 |
| Rank IC IR (annualized) | +0.95 |

### Intraday_vs_Overnight_Dominance_20D

- **factor_id:** `4992c42fcbd07098`
- **trajectory:** `95c8e990113f`
- **created:** 2026-05-13T18:31:18 (2023-2026 test regime)
- **phase:** original, round 0
- **expression:** `TS_ZSCORE(($close - $open) / ($open + 1e-8) / (ABS($return) + 1e-4), 20)`

**What it does:**

Measures the ratio of intraday return (close/open - 1) to total daily return, z-scored over a 20-day rolling window. When intraday moves dominate total return, the factor captures transient liquidity imbalances. High values (intraday dominates) predict mean-reversion; low values (overnight gap dominates) suggest informational content with less reversion.

**Metrics:**

| Metric | Value |
|--------|-------|
| Excess AAR (vs ^GSPC, net of 1bp cost) | -10.25% |
| Excess Sharpe | -1.00 |
| Excess MDD | -31.15% |
| Strategy AAR (net) | +9.80% |
| Strategy AAR (gross, no cost) | +10.08% |
| Strategy Sharpe (net) | +0.68 |
| Strategy MDD | -19.78% |
| Benchmark (^GSPC) AAR | +21.79% |
| Annual cost drag | +0.25% |
| Avg daily turnover | +20.14% |
| IC mean | -0.0035 |
| IC std | +0.1029 |
| IC IR (annualized) | -0.54 |
| Rank IC mean | +0.0057 |
| Rank IC std | +0.0954 |
| Rank IC IR (annualized) | +0.95 |

### Intraday_Reversal_Rank_63D

- **factor_id:** `9acc4441168a921b`
- **trajectory:** `95c8e990113f`
- **created:** 2026-05-13T18:31:18 (2023-2026 test regime)
- **phase:** original, round 0
- **expression:** `RANK(TS_RANK(TS_SUM(($close - $open) / ($open + 1e-8), 3), 63))`

**What it does:**

Ranks the 3-day cumulative intraday return (close-to-open) within its 63-day historical distribution using time-series rank. Stocks with top-ranked 3-day intraday moves are expected to mean-revert over the next 2-5 days. Cross-sectional RANK is applied for comparability across instruments.

**Metrics:**

| Metric | Value |
|--------|-------|
| Excess AAR (vs ^GSPC, net of 1bp cost) | -10.25% |
| Excess Sharpe | -1.00 |
| Excess MDD | -31.15% |
| Strategy AAR (net) | +9.80% |
| Strategy AAR (gross, no cost) | +10.08% |
| Strategy Sharpe (net) | +0.68 |
| Strategy MDD | -19.78% |
| Benchmark (^GSPC) AAR | +21.79% |
| Annual cost drag | +0.25% |
| Avg daily turnover | +20.14% |
| IC mean | -0.0035 |
| IC std | +0.1029 |
| IC IR (annualized) | -0.54 |
| Rank IC mean | +0.0057 |
| Rank IC std | +0.0954 |
| Rank IC IR (annualized) | +0.95 |

### Shadow_Asymmetry_10D

- **factor_id:** `9e02556297a4393b`
- **trajectory:** `02195972fc2b`
- **created:** 2026-05-13T18:31:28 (2023-2026 test regime)
- **phase:** mutation, round 1
- **expression:** `RANK(TS_MEAN(((($close - $low) - ($high - $close)) / ($high - $low + 1e-8)), 10))`

**What it does:**

10-day rolling mean of the daily shadow asymmetry ratio, defined as (lower_shadow - upper_shadow) / (high - low + 1e-8), where lower_shadow = close - low and upper_shadow = high - close. Positive values indicate persistent intraday buying support; negative values indicate overhead supply. Cross-sectionally ranked for comparability.

**Metrics:**

| Metric | Value |
|--------|-------|
| Excess AAR (vs ^GSPC, net of 1bp cost) | -10.25% |
| Excess Sharpe | -1.00 |
| Excess MDD | -31.15% |
| Strategy AAR (net) | +9.80% |
| Strategy AAR (gross, no cost) | +10.08% |
| Strategy Sharpe (net) | +0.68 |
| Strategy MDD | -19.78% |
| Benchmark (^GSPC) AAR | +21.79% |
| Annual cost drag | +0.25% |
| Avg daily turnover | +20.14% |
| IC mean | -0.0035 |
| IC std | +0.1029 |
| IC IR (annualized) | -0.54 |
| Rank IC mean | +0.0057 |
| Rank IC std | +0.0954 |
| Rank IC IR (annualized) | +0.95 |

### Closing_Range_Position_10D

- **factor_id:** `2a20bede428e9bad`
- **trajectory:** `02195972fc2b`
- **created:** 2026-05-13T18:31:28 (2023-2026 test regime)
- **phase:** mutation, round 1
- **expression:** `RANK(TS_MEAN(($close - $low) / ($high - $low + 1e-8), 10))`

**What it does:**

10-day rolling mean of the daily closing range position (close - low) / (high - low + 1e-8), capturing where within the daily range the stock closes. A consistently high value indicates persistent intraday buying strength. Cross-sectionally ranked.

**Metrics:**

| Metric | Value |
|--------|-------|
| Excess AAR (vs ^GSPC, net of 1bp cost) | -10.25% |
| Excess Sharpe | -1.00 |
| Excess MDD | -31.15% |
| Strategy AAR (net) | +9.80% |
| Strategy AAR (gross, no cost) | +10.08% |
| Strategy Sharpe (net) | +0.68 |
| Strategy MDD | -19.78% |
| Benchmark (^GSPC) AAR | +21.79% |
| Annual cost drag | +0.25% |
| Avg daily turnover | +20.14% |
| IC mean | -0.0035 |
| IC std | +0.1029 |
| IC IR (annualized) | -0.54 |
| Rank IC mean | +0.0057 |
| Rank IC std | +0.0954 |
| Rank IC IR (annualized) | +0.95 |

### Body_Decisiveness_10D

- **factor_id:** `026c149189bb95d6`
- **trajectory:** `02195972fc2b`
- **created:** 2026-05-13T18:31:28 (2023-2026 test regime)
- **phase:** mutation, round 1
- **expression:** `RANK(TS_MEAN(ABS($close - $open) / ($high - $low + 1e-8), 10))`

**What it does:**

10-day rolling mean of the candlestick body decisiveness, defined as |close - open| / (high - low + 1e-8). High values indicate decisive closes relative to the daily range, which amplifies the shadow asymmetry signal. Cross-sectionally ranked.

**Metrics:**

| Metric | Value |
|--------|-------|
| Excess AAR (vs ^GSPC, net of 1bp cost) | -10.25% |
| Excess Sharpe | -1.00 |
| Excess MDD | -31.15% |
| Strategy AAR (net) | +9.80% |
| Strategy AAR (gross, no cost) | +10.08% |
| Strategy Sharpe (net) | +0.68 |
| Strategy MDD | -19.78% |
| Benchmark (^GSPC) AAR | +21.79% |
| Annual cost drag | +0.25% |
| Avg daily turnover | +20.14% |
| IC mean | -0.0035 |
| IC std | +0.1029 |
| IC IR (annualized) | -0.54 |
| Rank IC mean | +0.0057 |
| Rank IC std | +0.0954 |
| Rank IC IR (annualized) | +0.95 |

### Range_Compression_Close_Bias_10D

- **factor_id:** `d3be68c43e8a309d`
- **trajectory:** `ff43b5a386d3`
- **created:** 2026-05-13T22:06:51 (2023-2026 test regime)
- **phase:** mutation, round 1
- **expression:** `ZSCORE(TS_SUM(-TS_ZSCORE(($high - $low) / ($close + 1e-8), 20) * (($close - $low) / ($high - $low + 1e-8) - 0.5), 10))`

**What it does:**

Captures intraday range compression combined with directional close bias. The daily microstructure signal is the product of the negative z-score of normalized range (compression score) and the demeaned close position ratio. The composite is a 10-day rolling sum, cross-sectionally z-scored. Higher values indicate compressed range with close near upper extreme (bullish), lower values indicate compressed range with close near lower extreme (bearish).

**Metrics:**

| Metric | Value |
|--------|-------|
| Excess AAR (vs ^GSPC, net of 1bp cost) | -10.50% |
| Excess Sharpe | -1.07 |
| Excess MDD | -31.21% |
| Strategy AAR (net) | +9.55% |
| Strategy AAR (gross, no cost) | +9.83% |
| Strategy Sharpe (net) | +0.69 |
| Strategy MDD | -19.25% |
| Benchmark (^GSPC) AAR | +21.79% |
| Annual cost drag | +0.25% |
| Avg daily turnover | +20.09% |
| IC mean | -0.0042 |
| IC std | +0.1183 |
| IC IR (annualized) | -0.57 |
| Rank IC mean | +0.0062 |
| Rank IC std | +0.1050 |
| Rank IC IR (annualized) | +0.94 |

### Range_Compression_Score_20D

- **factor_id:** `152a2c71af81aaff`
- **trajectory:** `ff43b5a386d3`
- **created:** 2026-05-13T22:06:52 (2023-2026 test regime)
- **phase:** mutation, round 1
- **expression:** `RANK(-TS_ZSCORE(($high - $low) / ($close + 1e-8), 20))`

**What it does:**

Measures range compression relative to the 20-day historical norm, expressed as the negative time-series z-score of the normalized daily range (High-Low)/Close. Higher values indicate more compressed ranges relative to recent history. Cross-sectionally ranked for comparability.

**Metrics:**

| Metric | Value |
|--------|-------|
| Excess AAR (vs ^GSPC, net of 1bp cost) | -10.50% |
| Excess Sharpe | -1.07 |
| Excess MDD | -31.21% |
| Strategy AAR (net) | +9.55% |
| Strategy AAR (gross, no cost) | +9.83% |
| Strategy Sharpe (net) | +0.69 |
| Strategy MDD | -19.25% |
| Benchmark (^GSPC) AAR | +21.79% |
| Annual cost drag | +0.25% |
| Avg daily turnover | +20.09% |
| IC mean | -0.0042 |
| IC std | +0.1183 |
| IC IR (annualized) | -0.57 |
| Rank IC mean | +0.0062 |
| Rank IC std | +0.1050 |
| Rank IC IR (annualized) | +0.94 |

### Close_Position_Compression_Interaction_5D

- **factor_id:** `e1d95311aacd5ecf`
- **trajectory:** `ff43b5a386d3`
- **created:** 2026-05-13T22:06:52 (2023-2026 test regime)
- **phase:** mutation, round 1
- **expression:** `ZSCORE(TS_MEAN((1 - TS_RANK($high - $low, 20)) * (($close - $low) / ($high - $low + 1e-8) - 0.5), 5))`

**What it does:**

Computes a 5-day rolling mean of the interaction between inverted normalized range rank and the signed close position deviation from midpoint. Uses TS_RANK for range compression and direct close position ratio demeaned by 0.5. Captures short-term accumulation of directional microstructure signals over 5 days.

**Metrics:**

| Metric | Value |
|--------|-------|
| Excess AAR (vs ^GSPC, net of 1bp cost) | -10.50% |
| Excess Sharpe | -1.07 |
| Excess MDD | -31.21% |
| Strategy AAR (net) | +9.55% |
| Strategy AAR (gross, no cost) | +9.83% |
| Strategy Sharpe (net) | +0.69 |
| Strategy MDD | -19.25% |
| Benchmark (^GSPC) AAR | +21.79% |
| Annual cost drag | +0.25% |
| Avg daily turnover | +20.09% |
| IC mean | -0.0042 |
| IC std | +0.1183 |
| IC IR (annualized) | -0.57 |
| Rank IC mean | +0.0062 |
| Rank IC std | +0.1050 |
| Rank IC IR (annualized) | +0.94 |

### MomentumReversion_BollingerDeviation_5D

- **factor_id:** `d4e7169f7b89d3b5`
- **trajectory:** `b9d23c1b68ae`
- **created:** 2026-05-13T18:53:35 (2023-2026 test regime)
- **phase:** original, round 0
- **expression:** `-($close - BB_MIDDLE($close, 20)) / (BB_UPPER($close, 20) - BB_LOWER($close, 20) + 1e-8)`

**What it does:**

Captures momentum-reversion by measuring how far the current close deviates from its 20-day Bollinger middle band, normalized by the band width, then negated to signal reversion. Large positive deviations indicate overshoot and expected reversion.

**Metrics:**

| Metric | Value |
|--------|-------|
| Excess AAR (vs ^GSPC, net of 1bp cost) | -10.56% |
| Excess Sharpe | -1.02 |
| Excess MDD | -31.46% |
| Strategy AAR (net) | +9.30% |
| Strategy AAR (gross, no cost) | +9.58% |
| Strategy Sharpe (net) | +0.63 |
| Strategy MDD | -18.54% |
| Benchmark (^GSPC) AAR | +21.79% |
| Annual cost drag | +0.26% |
| Avg daily turnover | +20.24% |
| IC mean | +0.0005 |
| IC std | +0.1054 |
| IC IR (annualized) | +0.07 |
| Rank IC mean | +0.0061 |
| Rank IC std | +0.1063 |
| Rank IC IR (annualized) | +0.91 |

### MomentumReversion_OpenCloseRange_5D

- **factor_id:** `9e15c65556a87ab2`
- **trajectory:** `b9d23c1b68ae`
- **created:** 2026-05-13T18:53:35 (2023-2026 test regime)
- **phase:** original, round 0
- **expression:** `-TS_SUM($close - $open, 5) / (SQRT(5) * TS_MEAN($high - $low, 20) + 1e-8)`

**What it does:**

Measures the 5-day cumulative open-to-close directional move normalized by the trailing 20-day average intraday high-low range (as a volatility proxy scaled to weekly). Negated to signal mean reversion after outsized moves.

**Metrics:**

| Metric | Value |
|--------|-------|
| Excess AAR (vs ^GSPC, net of 1bp cost) | -10.56% |
| Excess Sharpe | -1.02 |
| Excess MDD | -31.46% |
| Strategy AAR (net) | +9.30% |
| Strategy AAR (gross, no cost) | +9.58% |
| Strategy Sharpe (net) | +0.63 |
| Strategy MDD | -18.54% |
| Benchmark (^GSPC) AAR | +21.79% |
| Annual cost drag | +0.26% |
| Avg daily turnover | +20.24% |
| IC mean | +0.0005 |
| IC std | +0.1054 |
| IC IR (annualized) | +0.07 |
| Rank IC mean | +0.0061 |
| Rank IC std | +0.1063 |
| Rank IC IR (annualized) | +0.91 |

### MomentumReversion_RSI_VolNorm_20D

- **factor_id:** `33b1597f76d9e106`
- **trajectory:** `b9d23c1b68ae`
- **created:** 2026-05-13T18:53:35 (2023-2026 test regime)
- **phase:** original, round 0
- **expression:** `-(RSI($close, 5) - 50) / (50 * SQRT(5 * TS_VAR($return, 20)) + 1e-8)`

**What it does:**

Uses the 5-day RSI deviation from 50 (neutral) as the momentum signal, normalized by the trailing 20-day return volatility scaled to weekly horizon. High positive values indicate overbought conditions relative to own volatility, signaling reversion.

**Metrics:**

| Metric | Value |
|--------|-------|
| Excess AAR (vs ^GSPC, net of 1bp cost) | -10.56% |
| Excess Sharpe | -1.02 |
| Excess MDD | -31.46% |
| Strategy AAR (net) | +9.30% |
| Strategy AAR (gross, no cost) | +9.58% |
| Strategy Sharpe (net) | +0.63 |
| Strategy MDD | -18.54% |
| Benchmark (^GSPC) AAR | +21.79% |
| Annual cost drag | +0.26% |
| Avg daily turnover | +20.24% |
| IC mean | +0.0005 |
| IC std | +0.1054 |
| IC IR (annualized) | +0.07 |
| Rank IC mean | +0.0061 |
| Rank IC std | +0.1063 |
| Rank IC IR (annualized) | +0.91 |

### ATR_Spike_Volume_Divergence_Factor

- **factor_id:** `f6717a90a8132cd0`
- **trajectory:** `012a6ee7906e`
- **created:** 2026-05-13T21:15:09 (2023-2026 test regime)
- **phase:** crossover, round 2
- **expression:** `RANK((-1 * SIGN($return)) * ($high - $low) / (TS_MEAN($high - $low, 10) + 1e-8) * TS_MEAN($volume, 20) / (TS_MEAN($volume, 60) * (1 + ABS(TS_SUM($return, 20))) + 1e-8))`

**What it does:**

Captures mean reversion by combining ATR spike ratio (current high-low range relative to 10-day mean range) with volume-price divergence (20-day average volume relative to 60-day average volume, deflated by absolute 20-day cumulative return). The factor is negatively signed by the daily return direction, targeting stocks with exhaustion signals across both volatility and volume dimensions.

**Metrics:**

| Metric | Value |
|--------|-------|
| Excess AAR (vs ^GSPC, net of 1bp cost) | -10.65% |
| Excess Sharpe | -1.11 |
| Excess MDD | -31.73% |
| Strategy AAR (net) | +9.28% |
| Strategy AAR (gross, no cost) | +9.56% |
| Strategy Sharpe (net) | +0.66 |
| Strategy MDD | -19.18% |
| Benchmark (^GSPC) AAR | +21.79% |
| Annual cost drag | +0.25% |
| Avg daily turnover | +20.09% |
| IC mean | -0.0031 |
| IC std | +0.1173 |
| IC IR (annualized) | -0.42 |
| Rank IC mean | +0.0073 |
| Rank IC std | +0.0963 |
| Rank IC IR (annualized) | +1.21 |

### Compression_Expansion_Signal_Factor

- **factor_id:** `35e55d32e38b3d19`
- **trajectory:** `012a6ee7906e`
- **created:** 2026-05-13T21:15:09 (2023-2026 test regime)
- **phase:** crossover, round 2
- **expression:** `RANK(-1 * SIGN($return) * TS_MEAN($high - $low, 5) / (TS_MEAN($high - $low, 20) + 1e-8))`

**What it does:**

Identifies stocks where current volatility (5-day mean range) has recently expanded relative to a longer baseline (20-day mean range), indicating a breakout from compression. Combined with the sign of recent return to capture mean reversion potential. The ratio of short-term to long-term range serves as the compression-expansion gate.

**Metrics:**

| Metric | Value |
|--------|-------|
| Excess AAR (vs ^GSPC, net of 1bp cost) | -10.65% |
| Excess Sharpe | -1.11 |
| Excess MDD | -31.73% |
| Strategy AAR (net) | +9.28% |
| Strategy AAR (gross, no cost) | +9.56% |
| Strategy Sharpe (net) | +0.66 |
| Strategy MDD | -19.18% |
| Benchmark (^GSPC) AAR | +21.79% |
| Annual cost drag | +0.25% |
| Avg daily turnover | +20.09% |
| IC mean | -0.0031 |
| IC std | +0.1173 |
| IC IR (annualized) | -0.42 |
| Rank IC mean | +0.0073 |
| Rank IC std | +0.0963 |
| Rank IC IR (annualized) | +1.21 |

### Volume_Quality_MeanReversion_Factor

- **factor_id:** `6e0c9cc0b59b73f8`
- **trajectory:** `012a6ee7906e`
- **created:** 2026-05-13T21:15:09 (2023-2026 test regime)
- **phase:** crossover, round 2
- **expression:** `RANK(-1 * SIGN(TS_SUM($return, 20)) * TS_MEAN($volume, 20) / (TS_MEAN($volume, 60) * (1 + ABS(TS_SUM($return, 20))) + 1e-8))`

**What it does:**

Measures volume elevation without price appreciation as a proxy for low-quality order flow. Computes the ratio of short-term (20-day) to long-term (60-day) average volume, deflated by the magnitude of cumulative 20-day returns, then applies cross-sectional ranking. Stocks with high volume but low returns are expected to mean-revert.

**Metrics:**

| Metric | Value |
|--------|-------|
| Excess AAR (vs ^GSPC, net of 1bp cost) | -10.65% |
| Excess Sharpe | -1.11 |
| Excess MDD | -31.73% |
| Strategy AAR (net) | +9.28% |
| Strategy AAR (gross, no cost) | +9.56% |
| Strategy Sharpe (net) | +0.66 |
| Strategy MDD | -19.18% |
| Benchmark (^GSPC) AAR | +21.79% |
| Annual cost drag | +0.25% |
| Avg daily turnover | +20.09% |
| IC mean | -0.0031 |
| IC std | +0.1173 |
| IC IR (annualized) | -0.42 |
| Rank IC mean | +0.0073 |
| Rank IC std | +0.0963 |
| Rank IC IR (annualized) | +1.21 |

### Overnight_Gap_LiquidityAdj_20D

- **factor_id:** `446d1f22c706569a`
- **trajectory:** `4204d7b55d42`
- **created:** 2026-05-13T19:03:00 (2023-2026 test regime)
- **phase:** original, round 0
- **expression:** `($open - DELAY($close, 1)) / (DELAY($close, 1) + 1e-8) / (RANK(TS_MEAN($close * $volume, 20)) + 1e-8)`

**What it does:**

This factor computes the overnight gap return (today's open minus yesterday's close, divided by yesterday's close) scaled by the cross-sectionally ranked 20-day average dollar volume. A large positive gap in an illiquid stock is expected to revert, so the factor negatively predicts 1-3 day forward returns.

**Metrics:**

| Metric | Value |
|--------|-------|
| Excess AAR (vs ^GSPC, net of 1bp cost) | -10.91% |
| Excess Sharpe | -1.12 |
| Excess MDD | -32.86% |
| Strategy AAR (net) | +8.94% |
| Strategy AAR (gross, no cost) | +9.21% |
| Strategy Sharpe (net) | +0.63 |
| Strategy MDD | -18.86% |
| Benchmark (^GSPC) AAR | +21.79% |
| Annual cost drag | +0.25% |
| Avg daily turnover | +19.86% |
| IC mean | -0.0017 |
| IC std | +0.1156 |
| IC IR (annualized) | -0.24 |
| Rank IC mean | +0.0079 |
| Rank IC std | +0.1029 |
| Rank IC IR (annualized) | +1.22 |

### Overnight_Gap_VolNorm_Signed_20D

- **factor_id:** `c8145e0a36c4073c`
- **trajectory:** `4204d7b55d42`
- **created:** 2026-05-13T19:03:00 (2023-2026 test regime)
- **phase:** original, round 0
- **expression:** `ZSCORE(($open - DELAY($close, 1)) / (DELAY($close, 1) + 1e-8)) / (ZSCORE(TS_MEAN($close * $volume, 20)) + 1 + 1e-8)`

**What it does:**

This factor measures the overnight gap return normalized by the z-score of the 20-day average dollar volume. By dividing the gap by the liquidity z-score, we isolate noise-driven gaps in illiquid stocks, expecting mean reversion within 1-3 days. The factor is cross-sectionally z-scored for comparability.

**Metrics:**

| Metric | Value |
|--------|-------|
| Excess AAR (vs ^GSPC, net of 1bp cost) | -10.91% |
| Excess Sharpe | -1.12 |
| Excess MDD | -32.86% |
| Strategy AAR (net) | +8.94% |
| Strategy AAR (gross, no cost) | +9.21% |
| Strategy Sharpe (net) | +0.63 |
| Strategy MDD | -18.86% |
| Benchmark (^GSPC) AAR | +21.79% |
| Annual cost drag | +0.25% |
| Avg daily turnover | +19.86% |
| IC mean | -0.0017 |
| IC std | +0.1156 |
| IC IR (annualized) | -0.24 |
| Rank IC mean | +0.0079 |
| Rank IC std | +0.1029 |
| Rank IC IR (annualized) | +1.22 |

### Gap_To_AvgDolVol_Rank_20D

- **factor_id:** `7edec97b00645ad3`
- **trajectory:** `4204d7b55d42`
- **created:** 2026-05-13T19:03:00 (2023-2026 test regime)
- **phase:** original, round 0
- **expression:** `TS_ZSCORE(($open - DELAY($close, 1)) / (DELAY($close, 1) + 1e-8), 20) / (RANK(TS_MEAN($close * $volume, 20)) + 1e-8)`

**What it does:**

This factor computes the time-series z-scored overnight gap return divided by the rank of 20-day average dollar volume. The time-series normalization of the gap captures unusually large gaps relative to the stock's own history, while the liquidity rank denominator ensures illiquid stocks with large gaps receive higher factor values, predicting stronger reversals.

**Metrics:**

| Metric | Value |
|--------|-------|
| Excess AAR (vs ^GSPC, net of 1bp cost) | -10.91% |
| Excess Sharpe | -1.12 |
| Excess MDD | -32.86% |
| Strategy AAR (net) | +8.94% |
| Strategy AAR (gross, no cost) | +9.21% |
| Strategy Sharpe (net) | +0.63 |
| Strategy MDD | -18.86% |
| Benchmark (^GSPC) AAR | +21.79% |
| Annual cost drag | +0.25% |
| Avg daily turnover | +19.86% |
| IC mean | -0.0017 |
| IC std | +0.1156 |
| IC IR (annualized) | -0.24 |
| Rank IC mean | +0.0079 |
| Rank IC std | +0.1029 |
| Rank IC IR (annualized) | +1.22 |

### Intraday_Directional_Consistency_20D

- **factor_id:** `e26d9ffe2331eb13`
- **trajectory:** `35ad6fdfaaad`
- **created:** 2026-05-13T18:36:58 (2023-2026 test regime)
- **phase:** mutation, round 1
- **expression:** `RANK(COUNT($close > $open, 20) / 20)`

**What it does:**

Measures the fraction of days over the past 20 days where the close price exceeds the open price, capturing persistent intraday directional bias. High values indicate systematic upward intraday movement consistent with institutional accumulation.

**Metrics:**

| Metric | Value |
|--------|-------|
| Excess AAR (vs ^GSPC, net of 1bp cost) | -11.38% |
| Excess Sharpe | -1.17 |
| Excess MDD | -33.48% |
| Strategy AAR (net) | +8.32% |
| Strategy AAR (gross, no cost) | +8.59% |
| Strategy Sharpe (net) | +0.58 |
| Strategy MDD | -20.25% |
| Benchmark (^GSPC) AAR | +21.79% |
| Annual cost drag | +0.25% |
| Avg daily turnover | +20.11% |
| IC mean | -0.0003 |
| IC std | +0.1013 |
| IC IR (annualized) | -0.05 |
| Rank IC mean | +0.0079 |
| Rank IC std | +0.0985 |
| Rank IC IR (annualized) | +1.27 |

### Price_Efficiency_Ratio_20D

- **factor_id:** `e88f03e8a21875be`
- **trajectory:** `35ad6fdfaaad`
- **created:** 2026-05-13T18:36:58 (2023-2026 test regime)
- **phase:** mutation, round 1
- **expression:** `RANK(DELTA($close, 20) / (TS_SUM(ABS(DELTA($close, 1)), 20) + 1e-8))`

**What it does:**

Measures the ratio of net price change over 20 days to the cumulative sum of absolute daily changes, capturing how efficiently price moves in one direction. A high ratio indicates directional persistence and low noise, consistent with informed accumulation.

**Metrics:**

| Metric | Value |
|--------|-------|
| Excess AAR (vs ^GSPC, net of 1bp cost) | -11.38% |
| Excess Sharpe | -1.17 |
| Excess MDD | -33.48% |
| Strategy AAR (net) | +8.32% |
| Strategy AAR (gross, no cost) | +8.59% |
| Strategy Sharpe (net) | +0.58 |
| Strategy MDD | -20.25% |
| Benchmark (^GSPC) AAR | +21.79% |
| Annual cost drag | +0.25% |
| Avg daily turnover | +20.11% |
| IC mean | -0.0003 |
| IC std | +0.1013 |
| IC IR (annualized) | -0.05 |
| Rank IC mean | +0.0079 |
| Rank IC std | +0.0985 |
| Rank IC IR (annualized) | +1.27 |

### Volume_Trend_Slope_40D

- **factor_id:** `df445e2b7f6884d5`
- **trajectory:** `35ad6fdfaaad`
- **created:** 2026-05-13T18:36:58 (2023-2026 test regime)
- **phase:** mutation, round 1
- **expression:** `RANK(REGBETA($volume, SEQUENCE(40), 40) / (TS_MEAN($volume, 40) + 1e-8))`

**What it does:**

Captures the normalized linear regression slope of daily volume over 40 days, divided by the 40-day mean volume. A positive slope indicates gradual volume accumulation, a hallmark of institutional positioning rather than sudden crowd-driven spikes.

**Metrics:**

| Metric | Value |
|--------|-------|
| Excess AAR (vs ^GSPC, net of 1bp cost) | -11.38% |
| Excess Sharpe | -1.17 |
| Excess MDD | -33.48% |
| Strategy AAR (net) | +8.32% |
| Strategy AAR (gross, no cost) | +8.59% |
| Strategy Sharpe (net) | +0.58 |
| Strategy MDD | -20.25% |
| Benchmark (^GSPC) AAR | +21.79% |
| Annual cost drag | +0.25% |
| Avg daily turnover | +20.11% |
| IC mean | -0.0003 |
| IC std | +0.1013 |
| IC IR (annualized) | -0.05 |
| Rank IC mean | +0.0079 |
| Rank IC std | +0.0985 |
| Rank IC IR (annualized) | +1.27 |

### VWAP_Momentum_Divergence_5D

- **factor_id:** `f090f9e364cb7267`
- **trajectory:** `015cfd241e98`
- **created:** 2026-05-13T18:22:17 (2023-2026 test regime)
- **phase:** original, round 0
- **expression:** `TS_MEAN(($volume / (TS_MEAN($volume, 5) + 1e-8)) * ($close / (($high + $low + $close) / 3) - 1), 5) - TS_PCTCHANGE($close, 5)`

**What it does:**

Computes the divergence between volume-weighted VWAP-anchored momentum and 5-day close-to-close momentum. VWAP proxy is (high+low+close)/3. Daily close-to-VWAP ratio is weighted by relative volume (daily volume / 5-day average volume). The divergence isolates volume-confirmed momentum quality.

**Metrics:**

| Metric | Value |
|--------|-------|
| Excess AAR (vs ^GSPC, net of 1bp cost) | -12.26% |
| Excess Sharpe | -1.19 |
| Excess MDD | -36.09% |
| Strategy AAR (net) | +7.23% |
| Strategy AAR (gross, no cost) | +7.50% |
| Strategy Sharpe (net) | +0.51 |
| Strategy MDD | -20.12% |
| Benchmark (^GSPC) AAR | +21.79% |
| Annual cost drag | +0.25% |
| Avg daily turnover | +20.15% |
| IC mean | -0.0020 |
| IC std | +0.1169 |
| IC IR (annualized) | -0.27 |
| Rank IC mean | +0.0058 |
| Rank IC std | +0.1236 |
| Rank IC IR (annualized) | +0.74 |

### Volume_Confirmed_Momentum_Rank_5D

- **factor_id:** `d3709d49c8346083`
- **trajectory:** `015cfd241e98`
- **created:** 2026-05-13T18:22:17 (2023-2026 test regime)
- **phase:** original, round 0
- **expression:** `RANK(TS_MEAN(($volume / (TS_MEAN($volume, 10) + 1e-8)) * ($close / (($high + $low + $close) / 3) - 1), 5))`

**What it does:**

Cross-sectional rank of the sum of daily close-to-VWAP signals weighted by above-average volume indicator over 5 days. Captures stocks where price strength is concentrated on high-volume days.

**Metrics:**

| Metric | Value |
|--------|-------|
| Excess AAR (vs ^GSPC, net of 1bp cost) | -12.26% |
| Excess Sharpe | -1.19 |
| Excess MDD | -36.09% |
| Strategy AAR (net) | +7.23% |
| Strategy AAR (gross, no cost) | +7.50% |
| Strategy Sharpe (net) | +0.51 |
| Strategy MDD | -20.12% |
| Benchmark (^GSPC) AAR | +21.79% |
| Annual cost drag | +0.25% |
| Avg daily turnover | +20.15% |
| IC mean | -0.0020 |
| IC std | +0.1169 |
| IC IR (annualized) | -0.27 |
| Rank IC mean | +0.0058 |
| Rank IC std | +0.1236 |
| Rank IC IR (annualized) | +0.74 |

### Low_Volume_Momentum_Penalty_5D

- **factor_id:** `b774b397dfc9ea1f`
- **trajectory:** `015cfd241e98`
- **created:** 2026-05-13T18:22:17 (2023-2026 test regime)
- **phase:** original, round 0
- **expression:** `RANK(TS_MEAN($return, 5) * (COUNT($volume > TS_MEAN($volume, 10), 5) / 5))`

**What it does:**

Measures 5-day close-to-close momentum adjusted by the fraction of days where volume was below average. High momentum on low-volume days is penalized. A higher value indicates momentum is volume-confirmed rather than noise-driven.

**Metrics:**

| Metric | Value |
|--------|-------|
| Excess AAR (vs ^GSPC, net of 1bp cost) | -12.26% |
| Excess Sharpe | -1.19 |
| Excess MDD | -36.09% |
| Strategy AAR (net) | +7.23% |
| Strategy AAR (gross, no cost) | +7.50% |
| Strategy Sharpe (net) | +0.51 |
| Strategy MDD | -20.12% |
| Benchmark (^GSPC) AAR | +21.79% |
| Annual cost drag | +0.25% |
| Avg daily turnover | +20.15% |
| IC mean | -0.0020 |
| IC std | +0.1169 |
| IC IR (annualized) | -0.27 |
| Rank IC mean | +0.0058 |
| Rank IC std | +0.1236 |
| Rank IC IR (annualized) | +0.74 |

### Price_Efficiency_Intraday_Consistency_20

- **factor_id:** `de5ff4c3d4c568d5`
- **trajectory:** `b7f34d3563ae`
- **created:** 2026-05-13T18:48:25 (2023-2026 test regime)
- **phase:** crossover, round 2
- **expression:** `RANK(DELTA($close, 20) / (TS_SUM(ABS(DELTA($close, 1)), 20) + 1e-8)) * RANK(COUNT($close > $open, 20) / 20)`

**What it does:**

Combines price path efficiency (net 20-day move divided by sum of absolute daily moves) with intraday directional consistency (fraction of days with positive open-to-close returns over 20 days). Both components are cross-sectionally ranked before multiplication to capture stocks with purposeful directional movement and sustained intraday buying pressure.

**Metrics:**

| Metric | Value |
|--------|-------|
| Excess AAR (vs ^GSPC, net of 1bp cost) | -12.29% |
| Excess Sharpe | -1.27 |
| Excess MDD | -35.73% |
| Strategy AAR (net) | +7.37% |
| Strategy AAR (gross, no cost) | +7.64% |
| Strategy Sharpe (net) | +0.55 |
| Strategy MDD | -16.47% |
| Benchmark (^GSPC) AAR | +21.79% |
| Annual cost drag | +0.25% |
| Avg daily turnover | +20.09% |
| IC mean | +0.0006 |
| IC std | +0.1058 |
| IC IR (annualized) | +0.08 |
| Rank IC mean | +0.0080 |
| Rank IC std | +0.0948 |
| Rank IC IR (annualized) | +1.33 |

### ShortVol_Freq_LongVol_Slope_Composite

- **factor_id:** `58a1045ee9c29bf6`
- **trajectory:** `b7f34d3563ae`
- **created:** 2026-05-13T18:48:26 (2023-2026 test regime)
- **phase:** crossover, round 2
- **expression:** `0.5 * RANK(COUNT($volume > TS_MEAN($volume, 10), 5) / 5) + 0.5 * RANK(REGBETA($volume / (TS_MEAN($volume, 40) + 1e-8), SEQUENCE(40), 40))`

**What it does:**

Dual-horizon volume confirmation factor combining short-term above-average volume frequency (fraction of last 5 days with volume exceeding 10-day mean) and long-term volume trend (linear regression slope of volume normalized by 40-day mean). Both components are cross-sectionally ranked and equally weighted.

**Metrics:**

| Metric | Value |
|--------|-------|
| Excess AAR (vs ^GSPC, net of 1bp cost) | -12.29% |
| Excess Sharpe | -1.27 |
| Excess MDD | -35.73% |
| Strategy AAR (net) | +7.37% |
| Strategy AAR (gross, no cost) | +7.64% |
| Strategy Sharpe (net) | +0.55 |
| Strategy MDD | -16.47% |
| Benchmark (^GSPC) AAR | +21.79% |
| Annual cost drag | +0.25% |
| Avg daily turnover | +20.09% |
| IC mean | +0.0006 |
| IC std | +0.1058 |
| IC IR (annualized) | +0.08 |
| Rank IC mean | +0.0080 |
| Rank IC std | +0.0948 |
| Rank IC IR (annualized) | +1.33 |

### Triple_Screen_Momentum_20

- **factor_id:** `b87901c7bea2f1f9`
- **trajectory:** `b7f34d3563ae`
- **created:** 2026-05-13T18:48:26 (2023-2026 test regime)
- **phase:** crossover, round 2
- **expression:** `RANK(DELTA($close, 20) / (TS_SUM(ABS(DELTA($close, 1)), 20) + 1e-8)) * RANK(COUNT($close > $open, 20) / 20) * (0.5 * RANK(COUNT($volume > TS_MEAN($volume, 10), 5) / 5) + 0.5 * RANK(REGBETA($volume / (TS_MEAN($volume, 40) + 1e-8), SEQUENCE(40), 40)))`

**What it does:**

Full composite factor multiplying three cross-sectionally ranked components: price efficiency (20-day net move over total path), intraday consistency (20-day fraction of positive open-to-close days), and dual-horizon volume confirmation (average of short-term volume frequency and long-term volume slope rank). Multiplicative combination ensures only stocks passing all three quality screens simultaneously are ranked highly.

**Metrics:**

| Metric | Value |
|--------|-------|
| Excess AAR (vs ^GSPC, net of 1bp cost) | -12.29% |
| Excess Sharpe | -1.27 |
| Excess MDD | -35.73% |
| Strategy AAR (net) | +7.37% |
| Strategy AAR (gross, no cost) | +7.64% |
| Strategy Sharpe (net) | +0.55 |
| Strategy MDD | -16.47% |
| Benchmark (^GSPC) AAR | +21.79% |
| Annual cost drag | +0.25% |
| Avg daily turnover | +20.09% |
| IC mean | +0.0006 |
| IC std | +0.1058 |
| IC IR (annualized) | +0.08 |
| Rank IC mean | +0.0080 |
| Rank IC std | +0.0948 |
| Rank IC IR (annualized) | +1.33 |

### Kyle_Lambda_Ratio_20D

- **factor_id:** `ee62e82f10bc968d`
- **trajectory:** `b2c3d672067b`
- **created:** 2026-05-13T17:25:00 (2019-2020 test regime)
- **phase:** original, round 0
- **expression:** `RANK(TS_MEAN(ABS($close - $open) / ($volume + 1e-8), 20) / (TS_MEAN(ABS($open - DELAY($close, 1)) / ($volume + 1e-8), 20) + 1e-8))`

**What it does:**

This factor computes the ratio of the 20-day rolling mean of closing-session price-impact (|close - open| / volume) to the 20-day rolling mean of opening-session price-impact (|open - prev_close| / volume). A high ratio indicates informed institutional accumulation via stealth buying at the open and urgency at the close, predicting positive 5-10 day forward returns. Cross-sectionally ranked each day.

**Metrics:**

| Metric | Value |
|--------|-------|
| Excess AAR (vs ^GSPC, net of 1bp cost) | — |
| Excess Sharpe | — |
| Excess MDD | — |
| Strategy AAR (net) | — |
| Strategy AAR (gross, no cost) | — |
| Strategy Sharpe (net) | — |
| Strategy MDD | — |
| Benchmark (^GSPC) AAR | — |
| Annual cost drag | — |
| Avg daily turnover | — |
| IC mean | — |
| IC std | — |
| IC IR (annualized) | — |
| Rank IC mean | — |
| Rank IC std | — |
| Rank IC IR (annualized) | — |

### Kyle_Lambda_Divergence_Trend_20D

- **factor_id:** `534f3b9d2b0eee49`
- **trajectory:** `b2c3d672067b`
- **created:** 2026-05-13T17:25:00 (2019-2020 test regime)
- **phase:** original, round 0
- **expression:** `RANK(TS_ZSCORE(ABS($close - $open) / (ABS($open - DELAY($close, 1)) + 1e-8), 20))`

**What it does:**

This factor captures the trend in the divergence between close-session and open-session price-impact over 20 days. It computes the time-series z-score of the daily ratio (|close-open|/volume) / (|open-prev_close|/volume) over 20 days, identifying stocks where the close-to-open lambda ratio is abnormally high relative to its own recent history, signaling increasing institutional accumulation.

**Metrics:**

| Metric | Value |
|--------|-------|
| Excess AAR (vs ^GSPC, net of 1bp cost) | — |
| Excess Sharpe | — |
| Excess MDD | — |
| Strategy AAR (net) | — |
| Strategy AAR (gross, no cost) | — |
| Strategy Sharpe (net) | — |
| Strategy MDD | — |
| Benchmark (^GSPC) AAR | — |
| Annual cost drag | — |
| Avg daily turnover | — |
| IC mean | — |
| IC std | — |
| IC IR (annualized) | — |
| Rank IC mean | — |
| Rank IC std | — |
| Rank IC IR (annualized) | — |

### Kyle_Lambda_Volume_Weighted_Ratio_20D

- **factor_id:** `2fe969c01d59e84e`
- **trajectory:** `b2c3d672067b`
- **created:** 2026-05-13T17:25:00 (2019-2020 test regime)
- **phase:** original, round 0
- **expression:** `RANK(TS_MEAN((ABS($close - $open) - ABS($open - DELAY($close, 1))) / ($volume + 1e-8), 20))`

**What it does:**

This factor measures the 20-day average of the close-session price-impact normalized by the open-session price-impact, where each session's impact is volume-weighted. The close impact uses the close-to-open return magnitude and the open impact uses the overnight gap magnitude, both scaled by volume. Cross-sectional rank is applied for comparability.

**Metrics:**

| Metric | Value |
|--------|-------|
| Excess AAR (vs ^GSPC, net of 1bp cost) | — |
| Excess Sharpe | — |
| Excess MDD | — |
| Strategy AAR (net) | — |
| Strategy AAR (gross, no cost) | — |
| Strategy Sharpe (net) | — |
| Strategy MDD | — |
| Benchmark (^GSPC) AAR | — |
| Annual cost drag | — |
| Avg daily turnover | — |
| IC mean | — |
| IC std | — |
| IC IR (annualized) | — |
| Rank IC mean | — |
| Rank IC std | — |
| Rank IC IR (annualized) | — |

### Close_Position_Ratio_20D

- **factor_id:** `77b52992c2ad0594`
- **trajectory:** `fa25d412399b`
- **created:** 2026-05-13T17:30:48 (2019-2020 test regime)
- **phase:** original, round 0
- **expression:** `TS_MEAN(($close - $low) / ($high - $low + 1e-8), 20)`

**What it does:**

Computes the 20-day rolling mean of the close-position ratio (close - low) / (high - low), capturing the tendency of price to close near the high over a 20-day window. Higher values indicate sustained end-of-day buying pressure, consistent with institutional accumulation behavior.

**Metrics:**

| Metric | Value |
|--------|-------|
| Excess AAR (vs ^GSPC, net of 1bp cost) | — |
| Excess Sharpe | — |
| Excess MDD | — |
| Strategy AAR (net) | — |
| Strategy AAR (gross, no cost) | — |
| Strategy Sharpe (net) | — |
| Strategy MDD | — |
| Benchmark (^GSPC) AAR | — |
| Annual cost drag | — |
| Avg daily turnover | — |
| IC mean | — |
| IC std | — |
| IC IR (annualized) | — |
| Rank IC mean | — |
| Rank IC std | — |
| Rank IC IR (annualized) | — |

### Ranked_Close_Position_Ratio_20D

- **factor_id:** `d5b69be42b1b43da`
- **trajectory:** `fa25d412399b`
- **created:** 2026-05-13T17:30:48 (2019-2020 test regime)
- **phase:** original, round 0
- **expression:** `RANK(TS_MEAN(($close - $low) / ($high - $low + 1e-8), 20))`

**What it does:**

Cross-sectionally ranks the 20-day rolling mean of the close-position ratio (close - low) / (high - low). This rank-normalizes the institutional accumulation signal across all instruments on each day, making it comparable across different market conditions.

**Metrics:**

| Metric | Value |
|--------|-------|
| Excess AAR (vs ^GSPC, net of 1bp cost) | — |
| Excess Sharpe | — |
| Excess MDD | — |
| Strategy AAR (net) | — |
| Strategy AAR (gross, no cost) | — |
| Strategy Sharpe (net) | — |
| Strategy MDD | — |
| Benchmark (^GSPC) AAR | — |
| Annual cost drag | — |
| Avg daily turnover | — |
| IC mean | — |
| IC std | — |
| IC IR (annualized) | — |
| Rank IC mean | — |
| Rank IC std | — |
| Rank IC IR (annualized) | — |

### Volume_Weighted_Close_Position_10D

- **factor_id:** `94f443cc3737a5f8`
- **trajectory:** `fa25d412399b`
- **created:** 2026-05-13T17:30:48 (2019-2020 test regime)
- **phase:** original, round 0
- **expression:** `RANK(TS_MEAN(($close - $low) / ($high - $low + 1e-8) * $volume / (TS_MEAN($volume, 10) + 1e-8), 10))`

**What it does:**

Computes the 10-day rolling mean of the close-position ratio weighted by a volume proxy. The volume-relative term (daily volume divided by its 10-day mean) scales the close-position signal by relative volume activity, emphasizing days with above-average volume participation near the close.

**Metrics:**

| Metric | Value |
|--------|-------|
| Excess AAR (vs ^GSPC, net of 1bp cost) | — |
| Excess Sharpe | — |
| Excess MDD | — |
| Strategy AAR (net) | — |
| Strategy AAR (gross, no cost) | — |
| Strategy Sharpe (net) | — |
| Strategy MDD | — |
| Benchmark (^GSPC) AAR | — |
| Annual cost drag | — |
| Avg daily turnover | — |
| IC mean | — |
| IC std | — |
| IC IR (annualized) | — |
| Rank IC mean | — |
| Rank IC std | — |
| Rank IC IR (annualized) | — |

### Volume_Surge_Return_Signal_1D

- **factor_id:** `3210b816516c74f6`
- **trajectory:** `05d25cc894f2`
- **created:** 2026-05-13T17:38:02 (2019-2020 test regime)
- **phase:** original, round 0
- **expression:** `($volume / (DELAY($volume, 1) + 1e-8)) * SIGN($return)`

**What it does:**

Captures the joint condition of volume surge relative to prior day and positive return. Computes the ratio of current day volume to prior day volume, multiplied by the sign of today's return. A high positive value indicates both volume surge and positive price movement, consistent with institutional front-loaded accumulation.

**Metrics:**

| Metric | Value |
|--------|-------|
| Excess AAR (vs ^GSPC, net of 1bp cost) | — |
| Excess Sharpe | — |
| Excess MDD | — |
| Strategy AAR (net) | — |
| Strategy AAR (gross, no cost) | — |
| Strategy Sharpe (net) | — |
| Strategy MDD | — |
| Benchmark (^GSPC) AAR | — |
| Annual cost drag | — |
| Avg daily turnover | — |
| IC mean | +0.0087 |
| IC std | +0.1074 |
| IC IR (annualized) | +1.28 |
| Rank IC mean | +0.0091 |
| Rank IC std | +0.1058 |
| Rank IC IR (annualized) | +1.36 |

### Volume_Surge_Positive_Return_Rank_5D

- **factor_id:** `2dbce46895688f74`
- **trajectory:** `05d25cc894f2`
- **created:** 2026-05-13T17:38:02 (2019-2020 test regime)
- **phase:** original, round 0
- **expression:** `RANK($volume / (DELAY($volume, 1) + 1e-8)) * SIGN($return)`

**What it does:**

Ranks the volume ratio (current vs prior day) cross-sectionally, then multiplies by the sign of return to isolate stocks with both high relative volume and positive price action. Uses RANK for cross-sectional normalization to improve comparability across instruments.

**Metrics:**

| Metric | Value |
|--------|-------|
| Excess AAR (vs ^GSPC, net of 1bp cost) | — |
| Excess Sharpe | — |
| Excess MDD | — |
| Strategy AAR (net) | — |
| Strategy AAR (gross, no cost) | — |
| Strategy Sharpe (net) | — |
| Strategy MDD | — |
| Benchmark (^GSPC) AAR | — |
| Annual cost drag | — |
| Avg daily turnover | — |
| IC mean | +0.0087 |
| IC std | +0.1074 |
| IC IR (annualized) | +1.28 |
| Rank IC mean | +0.0091 |
| Rank IC std | +0.1058 |
| Rank IC IR (annualized) | +1.36 |

### Volume_Return_Momentum_5D

- **factor_id:** `db19254b27ae1f4f`
- **trajectory:** `05d25cc894f2`
- **created:** 2026-05-13T17:38:02 (2019-2020 test regime)
- **phase:** original, round 0
- **expression:** `TS_ZSCORE($volume / (DELAY($volume, 1) + 1e-8), 5) * SIGN($return)`

**What it does:**

Measures the time-series z-score of the volume ratio over the past 5 days, multiplied by the sign of today's return. This captures whether today's volume surge is unusual relative to recent history, combined with the direction of price movement, to identify institutional accumulation episodes.

**Metrics:**

| Metric | Value |
|--------|-------|
| Excess AAR (vs ^GSPC, net of 1bp cost) | — |
| Excess Sharpe | — |
| Excess MDD | — |
| Strategy AAR (net) | — |
| Strategy AAR (gross, no cost) | — |
| Strategy Sharpe (net) | — |
| Strategy MDD | — |
| Benchmark (^GSPC) AAR | — |
| Annual cost drag | — |
| Avg daily turnover | — |
| IC mean | +0.0087 |
| IC std | +0.1074 |
| IC IR (annualized) | +1.28 |
| Rank IC mean | +0.0091 |
| Rank IC std | +0.1058 |
| Rank IC IR (annualized) | +1.36 |
