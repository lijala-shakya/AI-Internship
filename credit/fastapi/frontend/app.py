# import streamlit as st
# import httpx
# import os 

# # Environment config
# BACKEND_BASE_URL = os.getenv("BACKEND_URL", "http://127.0.0.1:8000")
# API_URL = f"{BACKEND_BASE_URL}/predict"

# st.set_page_config(page_title="Default Risk Radar", layout="wide")

# st.title("Credit Card Default Prediction Dashboard")
# st.markdown("Select a sample presentation profile or fill in custom details manually to evaluate credit risk.")

# # --- PRESENTATION TEMPLATES (Dropdown values to auto-fill) ---
# st.subheader(" Customer Profile")

# # Define our demo scenarios
# DEMO_PROFILES = {
#     "Custom (Manual Input)": None,
    
#     "Scenario A: Low Risk Profile (Ideal Customer)": {
#         "LIMIT_BAL": 200000.0, "AGE": 34, "SEX": 2, "EDUCATION": 1, "MARRIAGE": 2,
#         "PAY_0": -1, "PAY_2": -1, "PAY_3": -1, "PAY_4": -1, "PAY_5": -1, "PAY_6": -1,
#         "BILL_AMT1": 1500.0, "BILL_AMT2": 1200.0, "BILL_AMT3": 3000.0, 
#         "BILL_AMT4": 0.0, "BILL_AMT5": 500.0, "BILL_AMT6": 1000.0,
#         "PAY_AMT1": 1500.0, "PAY_AMT2": 1200.0, "PAY_AMT3": 3000.0, 
#         "PAY_AMT4": 0.0, "PAY_AMT5": 500.0, "PAY_AMT6": 1000.0,
#     },
    
#     "Scenario B: High Risk Profile (Active Defaulting)": {
#         "LIMIT_BAL": 30000.0, "AGE": 25, "SEX": 1, "EDUCATION": 2, "MARRIAGE": 1,
#         "PAY_0": 2, "PAY_2": 2, "PAY_3": 1, "PAY_4": 0, "PAY_5": 0, "PAY_6": 0,
#         "BILL_AMT1": 28000.0, "BILL_AMT2": 29000.0, "BILL_AMT3": 28500.0, 
#         "BILL_AMT4": 26000.0, "BILL_AMT5": 25000.0, "BILL_AMT6": 24000.0,
#         "PAY_AMT1": 0.0, "PAY_AMT2": 500.0, "PAY_AMT3": 0.0, 
#         "PAY_AMT4": 1000.0, "PAY_AMT5": 1000.0, "PAY_AMT6": 1000.0,
#     },
    
#     "Scenario C: Borderline Profile (Revolving/High Utilization)": {
#         "LIMIT_BAL": 80000.0, "AGE": 45, "SEX": 2, "EDUCATION": 3, "MARRIAGE": 1,
#         "PAY_0": 0, "PAY_2": 0, "PAY_3": 0, "PAY_4": 0, "PAY_5": 0, "PAY_6": 0,
#         "BILL_AMT1": 75000.0, "BILL_AMT2": 74000.0, "BILL_AMT3": 73000.0, 
#         "BILL_AMT4": 71000.0, "BILL_AMT5": 70000.0, "BILL_AMT6": 68000.0,
#         "PAY_AMT1": 3000.0, "PAY_AMT2": 3000.0, "PAY_AMT3": 3000.0, 
#         "PAY_AMT4": 2500.0, "PAY_AMT5": 2500.0, "PAY_AMT6": 2000.0,
#     }
# }

# selected_preset = st.selectbox("Choose a customer profile template to pre-populate the fields:", list(DEMO_PROFILES.keys()))
# preset_data = DEMO_PROFILES[selected_preset]

# # Helper function to get default fallback or preset values dynamically
# def get_val(field_key, default_val):
#     if preset_data and field_key in preset_data:
#         return preset_data[field_key]
#     return default_val

# # --- DATA ENTRY FORM ---
# with st.form("prediction_form"):
#     col1, col2, col3 = st.columns(3)

#     with col1:
#         st.subheader("User Demographics")
#         LIMIT_BAL  = st.number_input("Credit Limit (NTD)", value=get_val("LIMIT_BAL", 50000.0), step=5000.0)
#         AGE        = st.number_input("Age", value=get_val("AGE", 30), min_value=18, max_value=100)
        
#         # Selectbox mapping index to align with dynamic preset choices
#         sex_options = [1, 2]
#         SEX        = st.selectbox("Sex", options=sex_options, index=sex_options.index(get_val("SEX", 1)), format_func=lambda x: "Male" if x == 1 else "Female")
        
#         edu_options = [1, 2, 3, 4]
#         EDUCATION  = st.selectbox("Education", options=edu_options, index=edu_options.index(get_val("EDUCATION", 2)),
#                                    format_func=lambda x: {1:"Graduate School", 2:"University", 3:"High School", 4:"Other"}[x])
        
#         mar_options = [1, 2, 3]
#         MARRIAGE   = st.selectbox("Marriage Status", options=mar_options, index=mar_options.index(get_val("MARRIAGE", 2)),
#                                    format_func=lambda x: {1:"Married", 2:"Single", 3:"Other"}[x])

#     with col2:
#         st.subheader("Repayment History")
#         st.caption("Status: (-2: No consumption, -1: Paid in full, 0: Revolving credit, 1+: Months delay)")
#         PAY_0 = st.slider("PAY_0 (Most Recent)", -2, 8, get_val("PAY_0", 0))
#         PAY_2 = st.slider("PAY_2 (Month -2)", -2, 8, get_val("PAY_2", 0))
#         PAY_3 = st.slider("PAY_3 (Month -3)", -2, 8, get_val("PAY_3", 0))
#         PAY_4 = st.slider("PAY_4 (Month -4)", -2, 8, get_val("PAY_4", 0))
#         PAY_5 = st.slider("PAY_5 (Month -5)", -2, 8, get_val("PAY_5", 0))
#         PAY_6 = st.slider("PAY_6 (Month -6)", -2, 8, get_val("PAY_6", 0))

#     with col3:
#         st.subheader("Bill Statements (NTD)")
#         BILL_AMT1 = st.number_input("BILL_AMT1 (Most Recent)", value=get_val("BILL_AMT1", 0.0))
#         BILL_AMT2 = st.number_input("BILL_AMT2", value=get_val("BILL_AMT2", 0.0))
#         BILL_AMT3 = st.number_input("BILL_AMT3", value=get_val("BILL_AMT3", 0.0))
#         BILL_AMT4 = st.number_input("BILL_AMT4", value=get_val("BILL_AMT4", 0.0))
#         BILL_AMT5 = st.number_input("BILL_AMT5", value=get_val("BILL_AMT5", 0.0))
#         BILL_AMT6 = st.number_input("BILL_AMT6", value=get_val("BILL_AMT6", 0.0))

#     st.markdown("---")
#     st.subheader("Payment History (NTD)")
#     col4, col5 = st.columns(2)
#     with col4:
#         PAY_AMT1 = st.number_input("PAY_AMT1 (Most Recent Amount Paid)", value=get_val("PAY_AMT1", 0.0))
#         PAY_AMT2 = st.number_input("PAY_AMT2", value=get_val("PAY_AMT2", 0.0))
#         PAY_AMT3 = st.number_input("PAY_AMT3", value=get_val("PAY_AMT3", 0.0))
#     with col5:
#         PAY_AMT4 = st.number_input("PAY_AMT4", value=get_val("PAY_AMT4", 0.0))
#         PAY_AMT5 = st.number_input("PAY_AMT5", value=get_val("PAY_AMT5", 0.0))
#         PAY_AMT6 = st.number_input("PAY_AMT6", value=get_val("PAY_AMT6", 0.0))

#     submitted = st.form_submit_button("Analyze Risk Profile", type="primary")

# # --- POST SUBMIT HANDLING ---
# if submitted:
#     bill_vals    = [BILL_AMT1, BILL_AMT2, BILL_AMT3, BILL_AMT4, BILL_AMT5, BILL_AMT6]
#     pay_vals     = [PAY_AMT1,  PAY_AMT2,  PAY_AMT3,  PAY_AMT4,  PAY_AMT5,  PAY_AMT6]
#     pay_statuses = [PAY_0, PAY_2, PAY_3, PAY_4, PAY_5, PAY_6]

#     # Calculate engineered features exactly like training
#     AVG_BILL_AMT = sum(bill_vals) / 6
#     AVG_PAY_AMT  = sum(pay_vals) / 6
#     PAY_RATIO    = min(AVG_PAY_AMT / max(AVG_BILL_AMT, 1), 5)
#     NUM_DELAYS   = sum(1 for p in pay_statuses if p > 0)

#     payload = {
#         "LIMIT_BAL": LIMIT_BAL, "SEX": SEX, "EDUCATION": EDUCATION,
#         "MARRIAGE": MARRIAGE, "AGE": AGE,
#         "PAY_0": PAY_0, "PAY_2": PAY_2, "PAY_3": PAY_3,
#         "PAY_4": PAY_4, "PAY_5": PAY_5, "PAY_6": PAY_6,
#         "BILL_AMT1": BILL_AMT1, "BILL_AMT2": BILL_AMT2, "BILL_AMT3": BILL_AMT3,
#         "BILL_AMT4": BILL_AMT4, "BILL_AMT5": BILL_AMT5, "BILL_AMT6": BILL_AMT6,
#         "PAY_AMT1": PAY_AMT1, "PAY_AMT2": PAY_AMT2, "PAY_AMT3": PAY_AMT3,
#         "PAY_AMT4": PAY_AMT4, "PAY_AMT5": PAY_AMT5, "PAY_AMT6": PAY_AMT6,
#         "AVG_BILL_AMT": AVG_BILL_AMT, "AVG_PAY_AMT": AVG_PAY_AMT,
#         "PAY_RATIO": PAY_RATIO, "NUM_DELAYS": NUM_DELAYS
#     }

#     with st.spinner("Evaluating data against model..."):
#         try:
#             response = httpx.post(API_URL, json=payload, timeout=10)
#             response.raise_for_status()
#             result = response.json()

#             st.divider()
            
#             if result['prediction'] == 1:
#                 st.error("High Risk: Customer is predicted to default next month.")
#             else:
#                 st.success("Low Risk: Customer is predicted to maintain healthy repayment status.")

#             m1, m2, m3 = st.columns(3)
#             m1.metric("Risk Assessment", "DEFAULT" if result['prediction'] == 1 else "NON-DEFAULT")
#             m2.metric("Calculated Probability", f"{result['probability']:.4f}")
#             m3.metric("Decision Threshold", f"{result.get('threshold', 0.5)}")

#             st.progress(float(result['probability']),
#                         text=f"Model Confidence: {result['probability']:.2%}")

#         except httpx.HTTPStatusError as exc:
#             st.error(f"Backend Server Error: Failed with status code {exc.response.status_code}")
#         except Exception as e:
#             st.error(f"Unable to connect to service endpoint at {API_URL}. Details: {e}")





import streamlit as st
import httpx
import os 

# --- 1. SETTINGS & INITIALIZATION ---
BACKEND_BASE_URL = os.getenv("BACKEND_URL", "http://backend:5000")
API_URL = f"{BACKEND_BASE_URL}/predict"

# Set page styling with a wide layout and clean default theme
st.set_page_config(
    page_title="RiskRadar | Credit Evaluation",
    page_icon="💳",
    layout="wide",
    initial_sidebar_state="expanded"
)

# --- 2. SIDEBAR PROFILES (Cleans up the main page area) ---
with st.sidebar:
    st.image("https://img.icons8.com/fluent/100/000000/card-security.png", width=80)
    st.title("RiskRadar Engine")
    st.markdown("---")
    st.subheader("📋 Core Configuration")
    
    DEMO_PROFILES = {
        "Custom (Manual Input)": None,
        "Scenario A: Low Risk Profile": {
            "LIMIT_BAL": 200000.0, "AGE": 34, "SEX": 2, "EDUCATION": 1, "MARRIAGE": 2,
            "PAY_0": -1, "PAY_2": -1, "PAY_3": -1, "PAY_4": -1, "PAY_5": -1, "PAY_6": -1,
            "BILL_AMT1": 1500.0, "BILL_AMT2": 1200.0, "BILL_AMT3": 3000.0, 
            "BILL_AMT4": 0.0, "BILL_AMT5": 500.0, "BILL_AMT6": 1000.0,
            "PAY_AMT1": 1500.0, "PAY_AMT2": 1200.0, "PAY_AMT3": 3000.0, 
            "PAY_AMT4": 0.0, "PAY_AMT5": 500.0, "PAY_AMT6": 1000.0,
        },
        "Scenario B: High Risk Profile": {
            "LIMIT_BAL": 30000.0, "AGE": 25, "SEX": 1, "EDUCATION": 2, "MARRIAGE": 1,
            "PAY_0": 2, "PAY_2": 2, "PAY_3": 1, "PAY_4": 0, "PAY_5": 0, "PAY_6": 0,
            "BILL_AMT1": 28000.0, "BILL_AMT2": 29000.0, "BILL_AMT3": 28500.0, 
            "BILL_AMT4": 26000.0, "BILL_AMT5": 25000.0, "BILL_AMT6": 24000.0,
            "PAY_AMT1": 0.0, "PAY_AMT2": 500.0, "PAY_AMT3": 0.0, 
            "PAY_AMT4": 1000.0, "PAY_AMT5": 1000.0, "PAY_AMT6": 1000.0,
        },
        "Scenario C: Borderline Profile": {
            "LIMIT_BAL": 80000.0, "AGE": 45, "SEX": 2, "EDUCATION": 3, "MARRIAGE": 1,
            "PAY_0": 0, "PAY_2": 0, "PAY_3": 0, "PAY_4": 0, "PAY_5": 0, "PAY_6": 0,
            "BILL_AMT1": 75000.0, "BILL_AMT2": 74000.0, "BILL_AMT3": 73000.0, 
            "BILL_AMT4": 71000.0, "BILL_AMT5": 70000.0, "BILL_AMT6": 68000.0,
            "PAY_AMT1": 3000.0, "PAY_AMT2": 3000.0, "PAY_AMT3": 3000.0, 
            "PAY_AMT4": 2500.0, "PAY_AMT5": 2500.0, "PAY_AMT6": 2000.0,
        }
    }
    
    selected_preset = st.selectbox("Select Target Profile Template:", list(DEMO_PROFILES.keys()))
    preset_data = DEMO_PROFILES[selected_preset]
    
    st.markdown("---")
    # st.caption("⚡ Powered by FastAPI & Scikit-Learn Inference Engine System.")

def get_val(field_key, default_val):
    if preset_data and field_key in preset_data:
        return preset_data[field_key]
    return default_val

# --- 3. MAIN APP HEADER ---
st.title("Credit Card Default Prediction Dashboard")
st.markdown("Evaluate macro-financial indicators, demographics, and transactional profiles to calculate risk parameters.")

# --- 4. ORGANIZED STEPPERS USING TABS (Saves tons of vertical scrolling) ---
st.markdown("### 🛠️ Account Matrix Inputs")
tab1, tab2, tab3 = st.tabs(["👤 Demographics", "📅 Repayment Timeline", "💰 Ledger Statements"])

with st.form("prediction_engine_form"):
    
    with tab1:
        st.subheader("Demographic & Identity Attributes")
        c1, c2 = st.columns(2)
        with c1:
            LIMIT_BAL = st.number_input("Credit Limit (NTD)", value=get_val("LIMIT_BAL", 50000.0), step=5000.0)
            AGE = st.number_input("Applicant Age", value=get_val("AGE", 30), min_value=18, max_value=100)
        with c2:
            sex_options = [1, 2]
            SEX = st.selectbox("Gender Identification", options=sex_options, index=sex_options.index(get_val("SEX", 1)), format_func=lambda x: "Male" if x == 1 else "Female")
            
            edu_options = [1, 2, 3, 4]
            EDUCATION = st.selectbox("Highest Educational Tier", options=edu_options, index=edu_options.index(get_val("EDUCATION", 2)),
                                       format_func=lambda x: {1:"Graduate School", 2:"University", 3:"High School", 4:"Other"}[x])
            
            mar_options = [1, 2, 3]
            MARRIAGE = st.selectbox("Civil Status", options=mar_options, index=mar_options.index(get_val("MARRIAGE", 2)),
                                      format_func=lambda x: {1:"Married", 2:"Single", 3:"Other"}[x])

    with tab2:
        st.subheader("Historical Repayment Logs")
        st.caption("Scale definition: `-2` = No consumption context, `-1` = Paid in full, `0` = Revolving balance utilization, `1+` = Month count lag delay.")
        
        c3, c4 = st.columns(2)
        with c3:
            PAY_0 = st.slider("PAY_0 (Current Month Status)", -2, 8, get_val("PAY_0", 0))
            PAY_2 = st.slider("PAY_2 (Month -2 History)", -2, 8, get_val("PAY_2", 0))
            PAY_3 = st.slider("PAY_3 (Month -3 History)", -2, 8, get_val("PAY_3", 0))
        with c4:
            PAY_4 = st.slider("PAY_4 (Month -4 History)", -2, 8, get_val("PAY_4", 0))
            PAY_5 = st.slider("PAY_5 (Month -5 History)", -2, 8, get_val("PAY_5", 0))
            PAY_6 = st.slider("PAY_6 (Month -6 History)", -2, 8, get_val("PAY_6", 0))

    with tab3:
        st.subheader("Historical Ledger Invoicing & Remittances")
        c5, c6 = st.columns(2)
        with c5:
            st.markdown("**Statement Balances (NTD)**")
            BILL_AMT1 = st.number_input("BILL_AMT1 (Latest Statement)", value=get_val("BILL_AMT1", 0.0))
            BILL_AMT2 = st.number_input("BILL_AMT2", value=get_val("BILL_AMT2", 0.0))
            BILL_AMT3 = st.number_input("BILL_AMT3", value=get_val("BILL_AMT3", 0.0))
            BILL_AMT4 = st.number_input("BILL_AMT4", value=get_val("BILL_AMT4", 0.0))
            BILL_AMT5 = st.number_input("BILL_AMT5", value=get_val("BILL_AMT5", 0.0))
            BILL_AMT6 = st.number_input("BILL_AMT6", value=get_val("BILL_AMT6", 0.0))
        with c6:
            st.markdown("**Settlement Payments (NTD)**")
            PAY_AMT1 = st.number_input("PAY_AMT1 (Latest Remittance)", value=get_val("PAY_AMT1", 0.0))
            PAY_AMT2 = st.number_input("PAY_AMT2", value=get_val("PAY_AMT2", 0.0))
            PAY_AMT3 = st.number_input("PAY_AMT3", value=get_val("PAY_AMT3", 0.0))
            PAY_AMT4 = st.number_input("PAY_AMT4", value=get_val("PAY_AMT4", 0.0))
            PAY_AMT5 = st.number_input("PAY_AMT5", value=get_val("PAY_AMT5", 0.0))
            PAY_AMT6 = st.number_input("PAY_AMT6", value=get_val("PAY_AMT6", 0.0))

    st.write("")
    submitted = st.form_submit_button("🚀 Execute Risk Analysis Pipeline", use_container_width=True)

# --- 5. VISUAL ANALYTICS OUTPUT SECTION ---
if submitted:
    bill_vals    = [BILL_AMT1, BILL_AMT2, BILL_AMT3, BILL_AMT4, BILL_AMT5, BILL_AMT6]
    pay_vals     = [PAY_AMT1,  PAY_AMT2,  PAY_AMT3,  PAY_AMT4,  PAY_AMT5,  PAY_AMT6]
    pay_statuses = [PAY_0, PAY_2, PAY_3, PAY_4, PAY_5, PAY_6]

    AVG_BILL_AMT = sum(bill_vals) / 6
    AVG_PAY_AMT  = sum(pay_vals) / 6
    PAY_RATIO    = min(AVG_PAY_AMT / max(AVG_BILL_AMT, 1), 5)
    NUM_DELAYS   = sum(1 for p in pay_statuses if p > 0)

    payload = {
        "LIMIT_BAL": LIMIT_BAL, "SEX": SEX, "EDUCATION": EDUCATION, "MARRIAGE": MARRIAGE, "AGE": AGE,
        "PAY_0": PAY_0, "PAY_2": PAY_2, "PAY_3": PAY_3, "PAY_4": PAY_4, "PAY_5": PAY_5, "PAY_6": PAY_6,
        "BILL_AMT1": BILL_AMT1, "BILL_AMT2": BILL_AMT2, "BILL_AMT3": BILL_AMT3, "BILL_AMT4": BILL_AMT4, "BILL_AMT5": BILL_AMT5, "BILL_AMT6": BILL_AMT6,
        "PAY_AMT1": PAY_AMT1, "PAY_AMT2": PAY_AMT2, "PAY_AMT3": PAY_AMT3, "PAY_AMT4": PAY_AMT4, "PAY_AMT5": PAY_AMT5, "PAY_AMT6": PAY_AMT6,
        "AVG_BILL_AMT": AVG_BILL_AMT, "AVG_PAY_AMT": AVG_PAY_AMT, "PAY_RATIO": PAY_RATIO, "NUM_DELAYS": NUM_DELAYS
    }

    st.markdown("---")
    st.subheader("🎯 Analytical Engine Outputs")
    
    with st.spinner("Streaming metrics to neural processing unit..."):
        try:
            response = httpx.post(API_URL, json=payload, timeout=10)
            response.raise_for_status()
            result = response.json()

            is_default = result['prediction'] == 1
            probability = float(result['probability'])
            threshold = float(result.get('threshold', 0.5))

            # Metric System Blocks
            m1, m2, m3 = st.columns(3)
            with m1:
                if is_default:
                    st.metric(label="System Verdict", value="DEFAULT RISK", delta="CRITICAL VULNERABILITY", delta_color="inverse")
                else:
                    st.metric(label="System Verdict", value="SECURE PROFILE", delta="STABLE REPAYMENT", delta_color="normal")
            with m2:
                st.metric(label="Calculated Default Probability", value=f"{probability:.4f}", delta=f"{(probability-threshold):.2f} vs Threshold")
            with m3:
                st.metric(label="Model Confidence Threshold", value=f"{threshold:.2f}")

            # Highlight Containers based on inference result
            if is_default:
                st.error(f"**High Account Default Vulnerability Detected:** This pattern crosses your baseline decision boundary criteria by {(probability*100):.1f}%. Immediate internal review recommended.")
            else:
                st.success(f"**Account Safe Status Confirmed:** Transactional records demonstrate robust payment-to-debt distribution profiles. Default risk falls well below the active warning threshholds.")
                
            # Full Bar Visualization
            st.progress(probability, text=f"Dynamic Exposure Ratio Index: {probability:.2%}")

        except httpx.HTTPStatusError as exc:
            st.error(f"Backend Server Failure: Response error {exc.response.status_code}")
        except Exception as e:
            st.error(f"Network transport pipeline exception at {API_URL}: {e}")