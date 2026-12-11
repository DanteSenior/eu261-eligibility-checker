"""Streamlit UI for the EU261 Eligibility Checker."""

import streamlit as st # For UI

st.set_page_config(page_title="EU261 Checker", page_icon="✈️", layout="centered") 

try: # Error handeling
    from eligibility import AIRPORTS, RULES, check
except RuntimeError as error:
    st.error(str(error))
    st.stop()

# Mobile template styling, uses big button
st.markdown("""
<style>
#MainMenu, header, footer {visibility: hidden;}
.block-container {max-width: 420px; padding-top: 1rem;}
.app-header {background: #003580; color: white; padding: 1rem; border-radius: 12px;
             text-align: center; font-size: 1.4rem; font-weight: 600; margin-bottom: 1rem;}
.stButton > button {width: 100%; height: 3rem; border-radius: 12px; font-size: 1.1rem;}
div[data-testid="stAlert"] {border-radius: 12px;}
</style>
""", unsafe_allow_html=True) # Not a huge fan of the styling

st.markdown('<div class="app-header">✈️ EU261 Checker</div>', unsafe_allow_html=True)

st.caption("Find out if your delayed flight qualifies for EU261 compensation.")

codes = list(AIRPORTS) # Airport station codes
# Using lambdas reducing verbosity
dep = st.selectbox("Departure airport", codes, format_func=lambda c: f"{c} – {AIRPORTS[c]['name']}")
arr = st.selectbox("Arrival airport", codes, index=1, format_func=lambda c: f"{c} – {AIRPORTS[c]['name']}")
eu_airline = st.checkbox("The airline is based in the EU") # List of EU airlines

delay = st.number_input("Arrival delay (hours)", min_value=0.0, value=3.0, step=0.5)
cause = st.selectbox("Cause of the delay", list(RULES["is_extraordinary"]))

if st.button("Check eligibility"): # Error handling
    try:
        eligible, amount, reason = check(dep, arr, eu_airline, delay, cause)
    except ValueError as error:
        st.warning(str(error))
    else:
        if eligible:
            st.success(f"✅ **Eligible: €{amount}**\n\n{reason}")
        else:

            st.error(f"❌ **Not eligible**\n\n{reason}")

st.caption("No personal data is stored. For guidance only")