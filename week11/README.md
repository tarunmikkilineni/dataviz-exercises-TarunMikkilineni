# Lab 11 – Superstore Performance Dashboard

## Objective
Design and publish a multi-page and multi-tab interactive dashboard using Streamlit and Plotly to analyse Superstore business performance and profitability.

## Task 1 – Where Tab
Added a new Where tab to the Overview page containing:

- A US choropleth map showing profit margin by state for 2017.
- A sorted horizontal bar chart showing profit margin by region.
- A diverging orange-white-blue colour scale centred on zero, representing losses, break-even and profits.

## Task 2 – Discounts Page
Created a new page under the Diagnose navigation section titled "How do discounts affect profit?"

The page contains three KPI cards:

- Sales sold at a discount: 52.6%.
- Discounted profit margin: -2.9%, which is 32.4 percentage points below the full-price margin.
- Loss-making order lines: 1,871.

## Key Findings
- The West region had the highest profit margin in 2017, at 17.5%.
- The Central region had the lowest regional profit margin, at 5.1%.
- Discounted sales had a negative overall profit margin.

## Tools Used
- Python
- Pandas
- Plotly
- Streamlit
- GitHub

## Dataset
Superstore dataset, 2014–2017, containing 9,994 order lines.

## Published Dashboard
Streamlit URL: https://tarun-superstore-lab11.streamlit.app/

## Conclusion
The multi-page dashboard was successfully deployed on Streamlit Community Cloud. The additional Where tab and Discounts page were implemented and verified successfully.
