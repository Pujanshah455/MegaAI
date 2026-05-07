"""
Finance Advisor - Streamlit App
Smart budgeting, investment planning, and financial calculators
Optimized for fast loading and performance
Permanent fix for running indicator issue
"""

import streamlit as st
import pandas as pd
import plotly.graph_objects as go
import plotly.express as px
from datetime import datetime

# Disable the running indicator completely
st.markdown(
    """
    <style>
        .element-container:has([data-testid="stStatusWidget"]) {
            display: none;
        }
        [data-testid="stStatusWidget"] {
            display: none !important;
        }
    </style>
    """,
    unsafe_allow_html=True
)

# Page configuration - Set at the very beginning
st.set_page_config(
    page_title="💰 Finance Advisor",
    layout="wide",
    page_icon="💰",
    initial_sidebar_state="expanded"
)

# Initialize persistent session state (only once, not on every rerun)
def initialize_session_state():
    """Initialize session state variables only if they don't exist"""
    if 'initialized' not in st.session_state:
        st.session_state.initialized = True
        # Budget defaults
        if 'budget_salary' not in st.session_state:
            st.session_state.budget_salary = 50000
        if 'budget_other_income' not in st.session_state:
            st.session_state.budget_other_income = 10000
        if 'budget_rent' not in st.session_state:
            st.session_state.budget_rent = 15000
        if 'budget_groceries' not in st.session_state:
            st.session_state.budget_groceries = 8000
        if 'budget_utilities' not in st.session_state:
            st.session_state.budget_utilities = 3000
        if 'budget_transport' not in st.session_state:
            st.session_state.budget_transport = 5000
        if 'budget_entertainment' not in st.session_state:
            st.session_state.budget_entertainment = 3000
        if 'budget_other_expenses' not in st.session_state:
            st.session_state.budget_other_expenses = 5000

# Call initialization once
initialize_session_state()

# Cache expensive computations
@st.cache_data
def calculate_sip(monthly_investment, duration_years, expected_return):
    """Calculate SIP returns with caching"""
    months = duration_years * 12
    monthly_rate = expected_return / (12 * 100)
    
    if monthly_rate > 0:
        future_value = monthly_investment * (((1 + monthly_rate) ** months - 1) / monthly_rate) * (1 + monthly_rate)
    else:
        future_value = monthly_investment * months
    
    return future_value, monthly_rate

@st.cache_data
def calculate_lumpsum(lump_sum, duration_years, expected_return):
    """Calculate lump sum returns with caching"""
    future_value = lump_sum * ((1 + expected_return/100) ** duration_years)
    return future_value

@st.cache_data
def calculate_emi(loan_amount, interest_rate, loan_tenure):
    """Calculate EMI with caching"""
    monthly_rate = interest_rate / (12 * 100)
    months = loan_tenure * 12
    
    if monthly_rate > 0:
        emi = loan_amount * monthly_rate * ((1 + monthly_rate) ** months) / (((1 + monthly_rate) ** months) - 1)
    else:
        emi = loan_amount / months
    
    total_payment = emi * months
    total_interest = total_payment - loan_amount
    return emi, total_payment, total_interest

@st.cache_data
def generate_investment_chart(years, invested_vals, future_vals):
    """Generate investment growth chart with caching"""
    fig = go.Figure()
    fig.add_trace(go.Scatter(x=years, y=invested_vals, name='Invested Amount', fill='tozeroy', mode='lines'))
    fig.add_trace(go.Scatter(x=years, y=future_vals, name='Future Value', fill='tonexty', mode='lines'))
    fig.update_layout(title='Investment Growth Over Time', xaxis_title='Years', yaxis_title='Amount')
    return fig

@st.cache_data
def generate_budget_pie_chart(categories, amounts):
    """Generate budget breakdown pie chart with caching"""
    expense_data = {'Category': categories, 'Amount': amounts}
    df = pd.DataFrame(expense_data)
    fig = px.pie(df, values='Amount', names='Category', title='Budget Breakdown')
    return fig

# Custom CSS
st.markdown("""
<style>
    .main-header {
        font-size: 3rem;
        color: #10b981;
        text-align: center;
        margin-bottom: 2rem;
    }
    .metric-card {
        background: linear-gradient(135deg, #667eea 0%, #764ba2 100%);
        padding: 1.5rem;
        border-radius: 10px;
        color: white;
        text-align: center;
    }
</style>
""", unsafe_allow_html=True)

# Header
st.markdown('<h1 class="main-header">💰 AI Finance Advisor</h1>', unsafe_allow_html=True)
st.markdown("**Your Personal Financial Planning Assistant**")

# Sidebar
with st.sidebar:
    st.header("⚙️ Settings")
    currency = st.selectbox("Currency", ["USD $", "EUR €", "GBP £", "INR ₹"], index=3)
    st.info("💡 **Tip:** Use this tool for financial planning and budgeting guidance.")

# Main tabs with lazy loading
tab1, tab2, tab3, tab4 = st.tabs(["💼 Budget Planner", "📈 Investment Calculator", "🏠 EMI Calculator", "💬 AI Advisor"])

with tab1:
    st.header("Budget Planner")
    
    col1, col2 = st.columns(2)
    
    with col1:
        st.subheader("Monthly Income")
        salary = st.number_input("Salary", min_value=0, value=50000, step=1000, key="budget_salary")
        other_income = st.number_input("Other Income", min_value=0, value=10000, step=1000, key="budget_other_income")
        total_income = salary + other_income
        st.success(f"**Total Income:** {currency.split()[1]}{total_income:,}")
    
    with col2:
        st.subheader("Monthly Expenses")
        rent = st.number_input("Rent/Mortgage", min_value=0, value=15000, step=1000, key="budget_rent")
        groceries = st.number_input("Groceries", min_value=0, value=8000, step=500, key="budget_groceries")
        utilities = st.number_input("Utilities", min_value=0, value=3000, step=500, key="budget_utilities")
        transport = st.number_input("Transportation", min_value=0, value=5000, step=500, key="budget_transport")
        entertainment = st.number_input("Entertainment", min_value=0, value=3000, step=500, key="budget_entertainment")
        other = st.number_input("Other Expenses", min_value=0, value=5000, step=500, key="budget_other_expenses")
        
        total_expenses = rent + groceries + utilities + transport + entertainment + other
        st.error(f"**Total Expenses:** {currency.split()[1]}{total_expenses:,}")
    
    # Budget Analysis
    st.subheader("Budget Analysis")
    savings = total_income - total_expenses
    savings_rate = (savings / total_income * 100) if total_income > 0 else 0
    
    col1, col2, col3 = st.columns(3)
    with col1:
        st.metric("Monthly Savings", f"{currency.split()[1]}{savings:,}", 
                 f"{savings_rate:.1f}% of income")
    with col2:
        st.metric("Annual Savings", f"{currency.split()[1]}{savings*12:,}")
    with col3:
        status = "Excellent" if savings_rate > 20 else "Good" if savings_rate > 10 else "Needs Improvement"
        st.metric("Status", status)
    
    # Pie chart with caching and error handling
    expense_categories = ['Rent', 'Groceries', 'Utilities', 'Transport', 'Entertainment', 'Other', 'Savings']
    expense_amounts = [float(rent), float(groceries), float(utilities), float(transport), float(entertainment), float(other), float(max(0, savings))]
    
    # Ensure chart always displays
    try:
        # If all values are zero or negative, add small positive values to make chart visible
        if all(amount <= 0 for amount in expense_amounts):
            expense_amounts = [0.1] * len(expense_amounts)
        else:
            # Replace any zero/negative values with small positive values
            expense_amounts = [amt if amt > 0 else 0.1 for amt in expense_amounts]
        
        # Generate chart with validation
        if len(expense_categories) != len(expense_amounts):
            st.error("Error: Category and amount mismatch")
        else:
            # Use cached chart generation
            fig = generate_budget_pie_chart(expense_categories, expense_amounts)
            st.plotly_chart(fig, use_container_width=True, key="budget_pie_chart")
    except Exception as e:
        st.error(f"Chart generation error: {str(e)}")
        # Fallback: create simple chart
        expense_amounts = [max(0.1, amt) for amt in expense_amounts]
        fig = generate_budget_pie_chart(expense_categories, expense_amounts)
        st.plotly_chart(fig, use_container_width=True)
    
    # Recommendations
    if savings_rate < 10:
        st.warning("⚠️ **Recommendation:** Try to increase your savings rate to at least 20% of income.")
    elif savings_rate < 20:
        st.info("💡 **Recommendation:** Good job! Try to push your savings rate above 20%.")
    else:
        st.success("✅ **Excellent!** You're saving well. Consider investing your surplus.")

with tab2:
    st.header("Investment Calculator")
    
    col1, col2 = st.columns(2)
    
    with col1:
        investment_type = st.selectbox("Investment Type", ["SIP (Monthly)", "Lump Sum"])
        
        if investment_type == "SIP (Monthly)":
            monthly_investment = st.number_input("Monthly Investment", min_value=0, max_value=1000000, value=5000, step=1000, key="sip_monthly")
            duration_years = st.slider("Investment Duration (Years)", 1, 30, 10, key="sip_duration")
            expected_return = st.slider("Expected Annual Return (%)", 1, 30, 12, key="sip_return")
            
            # Use cached calculation
            future_value, monthly_rate = calculate_sip(monthly_investment, duration_years, expected_return)
            total_invested = monthly_investment * duration_years * 12
            returns = future_value - total_invested
            
        else:  # Lump Sum
            lump_sum = st.number_input("Lump Sum Amount", min_value=0, max_value=10000000, value=100000, step=10000, key="lumpsum_amount")
            duration_years = st.slider("Investment Duration (Years)", 1, 30, 10, key="lumpsum_duration")
            expected_return = st.slider("Expected Annual Return (%)", 1, 30, 12, key="lumpsum_return")
            
            # Use cached calculation
            future_value = calculate_lumpsum(lump_sum, duration_years, expected_return)
            total_invested = lump_sum
            returns = future_value - total_invested
    
    with col2:
        st.subheader("Investment Summary")
        st.metric("Total Invested", f"{currency.split()[1]}{total_invested:,.0f}")
        # Prevent division by zero
        if total_invested > 0:
            returns_percentage = (returns/total_invested*100)
            st.metric("Expected Returns", f"{currency.split()[1]}{returns:,.0f}", 
                     f"{returns_percentage:.1f}%")
        else:
            st.metric("Expected Returns", f"{currency.split()[1]}{returns:,.0f}", 
                     "0.0%")
        st.metric("Maturity Value", f"{currency.split()[1]}{future_value:,.0f}")
        
        # Growth chart with error handling
        years = list(range(duration_years + 1))
        try:
            if investment_type == "SIP (Monthly)":
                invested_vals = [monthly_investment * 12 * y for y in years]
                # Handle edge case where monthly_rate is very small or zero
                if monthly_rate > 0.001:
                    future_vals = [monthly_investment * (((1 + monthly_rate) ** (y*12) - 1) / monthly_rate) * (1 + monthly_rate) if y > 0 else 0 for y in years]
                else:
                    # Simple calculation for zero/near-zero returns
                    future_vals = [monthly_investment * 12 * y for y in years]
            else:
                invested_vals = [lump_sum for y in years]
                future_vals = [lump_sum * ((1 + expected_return/100) ** y) for y in years]
            
            # Ensure we have valid data for chart
            if not invested_vals or not future_vals or len(invested_vals) != len(future_vals):
                st.warning("Invalid investment parameters. Please check your inputs.")
            else:
                # Replace any None/NaN values with zeros
                invested_vals = [v if v is not None else 0 for v in invested_vals]
                future_vals = [v if v is not None and not pd.isna(v) else 0 for v in future_vals]
                
                # Use cached chart generation with unique key
                fig = generate_investment_chart(years, invested_vals, future_vals)
                st.plotly_chart(fig, use_container_width=True, key="investment_chart")
        except Exception as e:
            st.error(f"Chart generation error: {str(e)}")
            # Fallback: create simple linear growth
            fallback_future = [total_invested * (1 + 0.1 * y) for y in years]
            fig = generate_investment_chart(years, invested_vals, fallback_future)
            st.plotly_chart(fig, use_container_width=True)

with tab3:
    st.header("EMI Calculator (Loan)")
    
    col1, col2 = st.columns(2)
    
    with col1:
        loan_amount = st.number_input("Loan Amount", min_value=0, max_value=1000000000, value=5000000, step=100000, key="loan_amount_input")
        interest_rate = st.slider("Annual Interest Rate (%)", 1.0, 20.0, 8.5, 0.1, key="interest_rate_slider")
        loan_tenure = st.slider("Loan Tenure (Years)", 1, 30, 15, key="loan_tenure_slider")
        
        # Use cached calculation
        emi, total_payment, total_interest = calculate_emi(loan_amount, interest_rate, loan_tenure)
    
    with col2:
        st.subheader("EMI Details")
        st.metric("Monthly EMI", f"{currency.split()[1]}{emi:,.0f}")
        st.metric("Total Interest", f"{currency.split()[1]}{total_interest:,.0f}")
        st.metric("Total Payment", f"{currency.split()[1]}{total_payment:,.0f}")
        
        # Pie chart for principal vs interest
        # Handle case where both values are zero
        principal_val = max(loan_amount, 0.1) if loan_amount == 0 and total_interest == 0 else loan_amount
        interest_val = total_interest if loan_amount > 0 or total_interest > 0 else 0
        
        fig = go.Figure(data=[go.Pie(
            labels=['Principal', 'Interest'],
            values=[principal_val, interest_val],
            hole=.3
        )])
        fig.update_layout(title='Loan Breakdown')
        st.plotly_chart(fig, use_container_width=True)

with tab4:
    st.header("AI Financial Advisor Chat")
    
    # Initialize session state for chat history
    if 'chat_history' not in st.session_state:
        st.session_state.chat_history = []
    
    st.info("💬 Ask questions about budgeting, investments, or financial planning!")
    
    # Display chat history
    if st.session_state.chat_history:
        st.subheader("Chat History")
        for chat in st.session_state.chat_history[-5:]:  # Show last 5 messages
            with st.expander(f"Q: {chat['question'][:50]}...", expanded=False):
                st.write(chat['answer'])
                st.caption(f"Time: {chat['timestamp']}")
    
    user_question = st.text_input("Your Question:", placeholder="e.g., How can I save more money?", key="ai_advisor_input")
    
    if st.button("Get Advice", key="get_advice_btn"):
        if user_question:
            with st.spinner("🤖 AI is analyzing your question..."):
                # Simple rule-based responses with enhanced advice
                responses = {
                    'save': "**Savings Tips:**\n- Follow the 50/30/20 rule (50% needs, 30% wants, 20% savings)\n- Automate your savings\n- Cut unnecessary subscriptions\n- Track your expenses daily\n- Build an emergency fund first",
                    'invest': "**Investment Tips:**\n- Start early to benefit from compounding\n- Diversify your portfolio\n- Consider SIP for regular investments\n- Review your portfolio quarterly\n- Don't time the market",
                    'budget': "**Budgeting Tips:**\n- List all income and expenses\n- Categorize your spending\n- Set realistic goals\n- Review monthly and adjust\n- Use budgeting apps for tracking",
                    'debt': "**Debt Management:**\n- Pay high-interest debts first\n- Consolidate if possible\n- Avoid new debt\n- Create a repayment plan\n- Consider balance transfer options",
                    'retirement': "**Retirement Planning:**\n- Start saving as early as possible\n- Aim for 15-20x annual expenses\n- Use tax-advantaged accounts\n- Increase contributions with salary hikes",
                    'emergency': "**Emergency Fund:**\n- Save 6 months of living expenses\n- Keep in liquid, accessible account\n- Don't invest this money\n- Replenish if you use it"
                }
                
                # Find matching advice
                advice = "I can help you with budgeting, saving, investing, debt management, retirement planning, and emergency funds. Please ask a specific question about any of these topics!"
                for key, value in responses.items():
                    if key in user_question.lower():
                        advice = value
                        break
                
                # Store in chat history
                st.session_state.chat_history.append({
                    'question': user_question,
                    'answer': advice,
                    'timestamp': datetime.now().strftime('%Y-%m-%d %H:%M:%S')
                })
                
                st.success(advice)
        else:
            st.warning("Please enter a question!")
    
    st.markdown("---")
    st.subheader("Common Financial Goals")
    
    col1, col2 = st.columns(2)
    with col1:
        st.markdown("""
        **Emergency Fund:**
        - Save 6 months of expenses
        - Keep in liquid account
        - Don't invest this money
        """)
        
        st.markdown("""
        **Retirement Planning:**
        - Start as early as possible
        - Aim for 15-20x annual expenses
        - Use tax-advantaged accounts
        """)
    
    with col2:
        st.markdown("""
        **Buying a Home:**
        - Save 20% down payment
        - Consider all costs (taxes, maintenance)
        - Get pre-approved for loan
        """)
        
        st.markdown("""
        **Child's Education:**
        - Start SIP early
        - Use education-specific funds
        - Consider inflation (10-12%)
        """)

# Footer
st.markdown("---")
st.markdown("""
<div style="text-align: center; color: #666;">
    <p>💰 AI Finance Advisor | Smart Financial Planning</p>
    <p><small>Disclaimer: This is for educational purposes only. Consult a financial advisor for personalized advice.</small></p>
</div>
""", unsafe_allow_html=True)
