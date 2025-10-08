# -------------------------------
# Lead Management Dashboard (Streamlit)
# -------------------------------

# 1️⃣ Import libraries
import streamlit as st
import pandas as pd
import matplotlib.pyplot as plt

# 2️⃣ Page configuration
st.set_page_config(
    page_title="Lead Management Dashboard",
    page_icon="📊",
    layout="wide"
)

# 3️⃣ App title
st.title("📊 Lead Management Dashboard")
st.markdown("Welcome! Filter and analyze your leads below.")

# 4️⃣ File uploader
uploaded_file = st.file_uploader("Upload your leads CSV file", type=["csv"])

# 5️⃣ Load default data if no file is uploaded
if uploaded_file is not None:
    df = pd.read_csv(uploaded_file)
else:
    # Sample leads
    data = {
        "Name": ["John Doe","Priya Sharma","Rahul Verma","Emily Chen","Aarav Mehta","Sophia Martinez","James Carter","Tanvi Kapoor","Lucas Nguyen","Meera Joshi"],
        "Email": ["john.doe@techwave.com","priya.sharma@finwise.in","rahul.v@designify.co","emily@healthnova.com","aarav.m@buildit.io","sophia.m@eduworld.org","james.c@autogrid.com","tanvi.k@finedge.com","lucas.n@greenpower.co","meera.j@retailhub.in"],
        "Company": ["TechWave","Finwise","Designify","HealthNova","BuildIt","EduWorld","AutoGrid","FinEdge","GreenPower","RetailHub"],
        "Job Title": ["Product Manager","CEO","UX Designer","Operations Lead","CTO","Teacher","Engineer","Financial Analyst","Project Lead","Marketing Manager"],
        "Industry": ["Software","Finance","Design","Healthcare","Construction","Education","Automotive","Finance","Energy","Retail"],
        "Location": ["New York","Mumbai","Bangalore","San Francisco","Delhi","Madrid","Chicago","Pune","Sydney","Mumbai"],
        "Lead Source": ["LinkedIn","Referral","Website","LinkedIn","Conference","Email Campaign","Website","LinkedIn","Referral","Conference"],
        "Interest Level": ["High","Medium","Low","High","High","Low","Medium","High","Medium","High"]
    }
    df = pd.DataFrame(data)
    st.info("Using sample leads.csv data")

# 6️⃣ Sidebar filters
st.sidebar.header("🔍 Filter Leads")
industry_filter = st.sidebar.multiselect("Industry", options=df["Industry"].unique())
location_filter = st.sidebar.multiselect("Location", options=df["Location"].unique())
interest_filter = st.sidebar.multiselect("Interest Level", options=df["Interest Level"].unique())

# 7️⃣ Apply filters
filtered_df = df.copy()
if industry_filter:
    filtered_df = filtered_df[filtered_df["Industry"].isin(industry_filter)]
if location_filter:
    filtered_df = filtered_df[filtered_df["Location"].isin(location_filter)]
if interest_filter:
    filtered_df = filtered_df[filtered_df["Interest Level"].isin(interest_filter)]

# 8️⃣ Tabs for organized layout
tab1, tab2, tab3 = st.tabs(["Summary Dashboard", "Filtered Leads", "Charts"])

# 9️⃣ Summary Dashboard Tab
with tab1:
    st.subheader("📈 Summary Metrics")
    col1, col2, col3 = st.columns(3)
    col1.metric("Total Leads", len(df))
    col2.metric("Filtered Leads", len(filtered_df))
    col3.metric("High-Interest Leads", (filtered_df["Interest Level"]=="High").sum())

    st.subheader("🟡 High-Interest Lead Highlights")
    # Highlight high-interest leads
    def highlight_high_interest(row):
        return ['background-color: yellow' if row['Interest Level']=="High" else '' for _ in row]
    st.dataframe(filtered_df.style.apply(highlight_high_interest, axis=1), use_container_width=True)

# 10️⃣ Filtered Leads Tab
with tab2:
    st.subheader("📋 Filtered Leads Table")
    with st.expander("Show / Hide Filtered Leads"):
        st.dataframe(filtered_df, use_container_width=True)
    st.download_button(
        label="💾 Download Filtered Leads",
        data=filtered_df.to_csv(index=False).encode('utf-8'),
        file_name='filtered_leads.csv',
        mime='text/csv'
    )

# 11️⃣ Charts Tab
with tab3:
    st.subheader("📊 Leads by Industry")
    st.bar_chart(filtered_df['Industry'].value_counts())

    st.subheader("🔥 Leads by Interest Level")
    interest_counts = filtered_df['Interest Level'].value_counts()
    fig, ax = plt.subplots()
    ax.pie(interest_counts, labels=interest_counts.index, autopct='%1.1f%%', startangle=90, colors=['green','orange','red'])
    ax.set_title("Interest Level Distribution")
    st.pyplot(fig)
