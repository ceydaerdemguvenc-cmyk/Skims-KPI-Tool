import streamlit as st
import pandas as pd
import matplotlib.pyplot as plt

st.set_page_config(page_title="SKIMS KPI Measurement Tool", layout="wide")

st.title("SKIMS KPI Measurement Tool")
st.write("Campaign: Try → Love → Repeat")
st.write("North Star: Increase 6-Month LTV")

st.sidebar.header("Business Assumptions")

paid_sessions = st.sidebar.number_input("Paid Sessions", value=200000)
aov = st.sidebar.number_input("Average Order Value (€)", value=85.0)
margin = st.sidebar.number_input("Contribution Margin (0-1)", value=0.65)
campaign_cost = st.sidebar.number_input("Campaign Cost (€)", value=400000.0)

st.header("Scenario Inputs")

col1, col2 = st.columns(2)

with col1:
    st.subheader("Baseline")
    base_cvr = st.number_input("Baseline CVR", value=0.035)
    base_repeat = st.number_input("Baseline Repeat Rate (90d)", value=0.28)
    base_ltv = st.number_input("Baseline 6-Month LTV (€)", value=120.0)

with col2:
    st.subheader("Actual (Ex-Post)")
    act_cvr = st.number_input("Actual CVR", value=0.038)
    act_repeat = st.number_input("Actual Repeat Rate (90d)", value=0.32)
    act_ltv = st.number_input("Actual 6-Month LTV (€)", value=138.0)

def calculate_results(cvr, repeat_rate):
    new_customers = paid_sessions * cvr
    second_orders = new_customers * repeat_rate
    revenue = (new_customers + second_orders) * aov
    profit = revenue * margin
    return new_customers, second_orders, revenue, profit

base_new, base_second, base_rev, base_profit = calculate_results(base_cvr, base_repeat)
act_new, act_second, act_rev, act_profit = calculate_results(act_cvr, act_repeat)

incremental_profit = act_profit - base_profit
romi = (incremental_profit - campaign_cost) / campaign_cost

st.header("Business Impact Summary")

summary = pd.DataFrame({
    "Metric": [
        "New Customers",
        "Second Orders",
        "Revenue (€)",
        "Profit (€)",
        "Incremental Profit (€)",
        "ROMI"
    ],
    "Baseline": [
        base_new,
        base_second,
        base_rev,
        base_profit,
        0,
        None
    ],
    "Actual": [
        act_new,
        act_second,
        act_rev,
        act_profit,
        incremental_profit,
        romi
    ]
})

st.dataframe(summary)

st.header("Charts")

fig1, ax1 = plt.subplots()
ax1.bar(["Baseline", "Actual"], [base_ltv, act_ltv])
ax1.set_title("6-Month LTV Comparison")
ax1.set_ylabel("€")
st.pyplot(fig1)

fig2, ax2 = plt.subplots()
ax2.bar(["ROMI"], [romi])
ax2.set_title("Marketing ROMI")
st.pyplot(fig2)

st.header("Automatic Recommendations")

if act_repeat < 0.35:
    st.write("• Repeat rate below target → Improve CRM follow-up and post-purchase emails.")

if act_ltv < 144:
    st.write("• LTV below target → Improve cross-sell and bundling strategy.")

if romi < 1.8:
    st.write("• ROMI below 1.8 → Reallocate budget to better-performing channels.")
