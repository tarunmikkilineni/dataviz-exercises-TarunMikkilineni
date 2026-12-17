import streamlit as st
import pandas as pd
import plotly.express as px
from pathlib import Path


# Page configuration, title and data source
st.set_page_config(page_title="World Happiness Report", page_icon="🌐", layout='wide')
st.title("🌍 World Happiness Dashboard")
st.caption("Source: World Happiness Report 2023 | Kaggle")

# Data Ingestion
DATA = Path(__file__).resolve().parent / "data" / "world_happiness_2023.csv"
if not DATA.exists():
    st.error("Missing data/world_happiness_2023.csv. Add the class dataset and rerun.")
    st.stop()
df = pd.read_csv(DATA)

df.columns = ['Country','Region','Score','GDP','Social_Support',
              'Life_Expectancy','Freedom','Generosity','Corruption']

# Side bar filters
with st.sidebar:
    st.header("Filters")
    regions = ['All Regions'] + sorted(df['Region'].unique().tolist())
    selected_region = st.selectbox("Region", regions)
    top_n = st.slider("Show top N", 5, 25, 15)
    

# filter data by region and top_n
filtered = df if selected_region == 'All Regions' else df[df['Region'] == selected_region]
top = filtered.nlargest(top_n, 'Score').sort_values('Score')

# KPI row 
col1, col2, col3 = st.columns(3)
col1.metric("Countries", len(filtered))
col2.metric("Avg Score", f"{filtered['Score'].mean():.2f}",
            f"{filtered['Score'].mean()-df['Score'].mean():+.2f} vs dataset")
col3.metric("Happiest", filtered.nlargest(1,'Score')['Country'].values[0])

st.divider()

# create top bar chart
fig = px.bar(top, x='Score', y='Country', orientation='h',
             labels={'Score': 'Happiness Score (0–10)', 'Country': ''},
             template='plotly_white', 
             title=f'Happiest {len(top)} Countries in 2023 - {selected_region}',
             height=600)

fig.update_layout(title_font=dict(family='Arial', size=13, color='slategrey'),
                  xaxis=dict(range=[0, 8.0]))


st.plotly_chart(fig, width='stretch') 


st.divider()
st.subheader("Happiness Compared to Dataset Average")
global_avg = df["Score"].mean()
comparison = filtered.copy()
comparison["Deviation"] = comparison["Score"] - global_avg
comparison = comparison.sort_values("Deviation")
max_dev = max(abs(df["Score"] - global_avg).max(), 0.01)
fig2 = px.bar(comparison, x="Deviation", y="Country", orientation="h",
              color="Deviation", color_continuous_scale="RdBu",
              color_continuous_midpoint=0, range_color=[-max_dev, max_dev],
              template="plotly_white", title="Happiness Score Deviation from Dataset Average",
              labels={"Deviation": "Difference from Dataset Average", "Country": ""},
              height=max(450, len(comparison) * 22))
fig2.add_vline(x=0, line_dash="dash", line_color="gray",
               annotation_text=f"Dataset average: {global_avg:.2f} (0 deviation)",
               annotation_position="top")
st.plotly_chart(fig2, width="stretch")
st.caption("Red indicates below-average happiness. Blue indicates above-average happiness.")

if st.button("Send balloons!"):
    st.balloons()

st.divider()
st.caption("Built with Streamlit + Plotly")