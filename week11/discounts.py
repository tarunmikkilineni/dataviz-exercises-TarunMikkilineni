# Lab 11 Task 2 — KPI band only
import streamlit as st
from utils import load_data, kpis

df = load_data()
period = f"{df['order_year'].min()}–{df['order_year'].max()}"
discounted = df[df['discount'] > 0]
full_price = df[df['discount'] == 0]

total_sales = kpis(df)['sales']
discount_sales = discounted['sales'].sum()
discount_margin = kpis(discounted)['margin']
full_margin = kpis(full_price)['margin']
margin_gap = (discount_margin - full_margin) * 100
loss_lines = int(df['profit'].lt(0).sum())

st.title('How do discounts affect profit?')
st.caption(f'All Superstore order lines, {period}. Margin = total profit / total sales.')

c1, c2, c3 = st.columns(3)
c1.metric('Sales sold at a discount', f'{discount_sales / total_sales:.1%}',
          border=True, height='stretch')
c2.metric('Discounted profit margin', f'{discount_margin:.1%}',
          f'{margin_gap:+.1f} pts vs full price',
          delta_color='blue' if margin_gap >= 0 else 'orange',
          border=True, height='stretch')
c3.metric('Loss-making order lines', f'{loss_lines:,}',
          border=True, height='stretch')
