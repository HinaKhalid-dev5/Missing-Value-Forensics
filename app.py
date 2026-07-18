import streamlit as st
import pandas as pd

st.set_page_config(page_title="Missing Value Forensics", layout="wide", page_icon="🔍")

# Load data
df = pd.read_csv('cleaned_diabetic_data.csv')
audit = pd.read_csv('missingness_audit.csv')

# Custom CSS
st.markdown("""
<style>
.main-header {
    padding: 20px 0px;
    border-bottom: 3px solid #0F766E;
    margin-bottom: 20px;
}
.badge-mcar {
    background-color: #DBEAFE;
    color: #1E40AF;
    padding: 4px 12px;
    border-radius: 12px;
    font-weight: 600;
    font-size: 14px;
}
.badge-mar {
    background-color: #FEF3C7;
    color: #92400E;
    padding: 4px 12px;
    border-radius: 12px;
    font-weight: 600;
    font-size: 14px;
}
.badge-mnar {
    background-color: #FEE2E2;
    color: #991B1B;
    padding: 4px 12px;
    border-radius: 12px;
    font-weight: 600;
    font-size: 14px;
}
div[data-testid="stMetric"] {
    background-color: #F1F5F9;
    padding: 15px;
    border-radius: 10px;
    border-left: 4px solid #0F766E;
}
</style>
""", unsafe_allow_html=True)

# Title section
st.markdown('<div class="main-header">', unsafe_allow_html=True)
st.title("🔍 Missing Value Forensics")
st.write("A real world data cleaning audit on hospital patient records.")
st.markdown('</div>', unsafe_allow_html=True)

st.markdown("**Dataset:** Diabetes 130 US Hospitals for Years 1999 to 2008 (UCI Machine Learning Repository)")
st.markdown("**Source:** https://archive.ics.uci.edu/dataset/296/diabetes+130-us+hospitals+for+years+1999-2008")
st.info("This dataset comes from 130 US hospitals between 1999 and 2008. The findings below describe missing data patterns from that time period, not current hospital practices.")

st.divider()

# Dataset overview
col1, col2, col3 = st.columns(3)
col1.metric("Total Rows", f"{df.shape[0]:,}")
col2.metric("Total Columns", df.shape[1])
col3.metric("Columns with Missing Data (before cleaning)", len(audit))

st.divider()

# Missingness summary
st.header("📊 Missingness Audit")
st.write("Nine columns had missing values before cleaning. Here is how much, and why.")

st.dataframe(
    audit[['column', 'missing_count', 'missing_percent']].sort_values('missing_percent', ascending=False),
    use_container_width=True,
    hide_index=True
)

st.divider()

# Classification breakdown
st.header("🏷️ Missingness Classification")
st.write("Each column was classified based on evidence, not assumption.")

tab1, tab2, tab3 = st.tabs(["🔵 MCAR", "🟡 MAR", "🔴 MNAR"])

with tab1:
    st.markdown('<span class="badge-mcar">Missing Completely At Random</span>', unsafe_allow_html=True)
    st.write("Missingness has no connection to other columns.")
    st.dataframe(audit[audit['classification'] == 'MCAR'][['column', 'missing_percent', 'treatment']], use_container_width=True, hide_index=True)

with tab2:
    st.markdown('<span class="badge-mar">Missing At Random</span>', unsafe_allow_html=True)
    st.write("Missingness is explained by another measurable column, admission_type_id.")
    st.dataframe(audit[audit['classification'] == 'MAR'][['column', 'missing_percent', 'treatment']], use_container_width=True, hide_index=True)

with tab3:
    st.markdown('<span class="badge-mnar">Missing Not At Random</span>', unsafe_allow_html=True)
    st.write("Missingness is tied to whether a measurement or test was performed at all.")
    st.dataframe(audit[audit['classification'] == 'MNAR'][['column', 'missing_percent', 'treatment']], use_container_width=True, hide_index=True)

st.divider()

# Before and after
st.header("⚖️ Before and After Cleaning")

col1, col2 = st.columns(2)
with col1:
    st.subheader("Before")
    st.metric("Missing cells across 9 columns", f"{audit['missing_count'].sum():,}")

with col2:
    st.subheader("After")
    st.metric("Missing cells remaining", int(df.isnull().sum().sum()))

st.divider()

# Data type fix
st.header("🔧 Data Type Correction")
st.write("Three columns were stored as numbers but are actually category codes, not real quantities. They were converted to category type:")
st.code("admission_type_id, discharge_disposition_id, admission_source_id")

st.divider()

# Duplicate check
st.header("🧹 Duplicate Check")
col1, col2 = st.columns(2)
col1.metric("Fully Duplicated Rows", "0")
col2.metric("Duplicate encounter_id", "0")

st.divider()

# Final data preview
st.header("✅ Cleaned Dataset Preview")
st.dataframe(df.head(20), use_container_width=True)