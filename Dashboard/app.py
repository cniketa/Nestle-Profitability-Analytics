from pathlib import Path
import pandas as pd
import streamlit as st
out=Path(__file__).resolve().parents[1]/'outputs/final'
st.title('Nestlé | Profitability and volatility diagnostics')
st.caption('Retrospective research; not a trading system.')
if not (out/'model_metrics.csv').exists(): st.error('Run main.py first'); st.stop()
f=pd.read_csv(out/'profitability_diagnostics.csv'); m=pd.read_csv(out/'model_metrics.csv'); p=pd.read_csv(out/'holdout_predictions.csv',parse_dates=['Date'])
st.subheader('Profitability'); period=st.selectbox('Reporting period',f.period_type.unique()); st.line_chart(f[f.period_type==period].set_index('report_year')[['operating_margin_pct','net_profit_margin_pct','trading_operating_margin_pct']]); st.dataframe(f[f.period_type==period][['report_year','revenue_effect','margin_effect','anomaly_z']])
st.subheader('Forecast evaluation'); st.dataframe(m[m.split=='holdout']); st.line_chart(p.set_index('Date')[['target','market_ridge','combined_ridge','combined_rf']]); st.dataframe(pd.read_csv(out/'financial_incremental_value.csv'))
st.subheader('Explainability'); st.caption('Associations, not causal effects.');
for name in ['market_rf','combined_rf']:
    if (out/(name+'_shap.png')).exists(): st.image(str(out/(name+'_shap.png')))
