import streamlit as st
import pandas as pd
import plotly.express as px
import plotly.graph_objects as go
import numpy as np

st.set_page_config(layout="wide", page_title="Advanced Multi-Chart Dashboard")
st.title("🚀 Advanced 7-Chart Data Analytics Dashboard")

# Data loading (same as before)
data_source = st.sidebar.radio("Data source", ["Upload File", "Use Backend API"])
df = None

if data_source == "Upload File":
    uploaded_file = st.sidebar.file_uploader("Upload CSV/JSON/Excel", type=["csv","json","xls","xlsx"])
    if uploaded_file is not None:
        if uploaded_file.name.endswith('.csv'):
            df = pd.read_csv(uploaded_file)
        elif uploaded_file.name.endswith('.json'):
            df = pd.read_json(uploaded_file)
        else:
            df = pd.read_excel(uploaded_file)

elif data_source == "Use Backend API":
    api_url = st.sidebar.text_input("Backend API URL", "http://localhost:5000")
    dataset_id = st.sidebar.text_input("Dataset ID")
    if dataset_id:
        try:
            import requests
            r = requests.post(f"{api_url}/datasets/{dataset_id}/query", json={"limit": 1000})
            if r.ok:
                data = r.json()
                df = pd.DataFrame(data['rows'])
        except:
            st.error("Backend not available, upload file instead")

if df is None:
    st.info("👆 Upload a file or connect to backend to start")
    st.stop()

# Clean data
df = df.drop_duplicates().reset_index(drop=True)

# KPIs
st.subheader("📊 Data Overview")
kpis = {
    'rows': len(df),
    'columns': len(df.columns),
    'numeric_cols': len(df.select_dtypes(include=['number']).columns)
}
col1, col2, col3 = st.columns(3)
col1.metric("Rows", kpis['rows'])
col2.metric("Columns", kpis['columns']) 
col3.metric("Numeric Columns", kpis['numeric_cols'])

# Data preview
with st.expander("📋 View Data Preview"):
    st.dataframe(df.head(10), use_container_width=True)

# 🔥 7-CHART ADVANCED LAYOUT
st.header("🎯 7 Advanced Charts for Precise Analysis")

# ROW 1: Basic Charts
col1, col2 = st.columns(2)
with col1:
    st.markdown("### 📈 **Line Chart**")
    line_x = st.selectbox("Line X", df.columns, key="line1", index=0)
    line_y = st.selectbox("Line Y", df.select_dtypes(include=['number']).columns, key="line2")
    fig1 = px.line(df, x=line_x, y=line_y, title=f"Trend: {line_y}")
    st.plotly_chart(fig1, use_container_width=True)

with col2:
    st.markdown("### 📊 **Bar Chart**")
    bar_x = st.selectbox("Bar X", df.columns, key="bar1", index=1)
    bar_y = st.selectbox("Bar Y", df.select_dtypes(include=['number']).columns, key="bar2")
    fig2 = px.bar(df, x=bar_x, y=bar_y, title=f"Distribution: {bar_y}")
    st.plotly_chart(fig2, use_container_width=True)

# ROW 2: Advanced Charts 1
col3, col4 = st.columns(2)
with col3:
    st.markdown("### 🔍 **Scatter Plot**")
    scatter_x = st.selectbox("Scatter X", df.select_dtypes(include=['number']).columns, key="scat1")
    scatter_y = st.selectbox("Scatter Y", df.select_dtypes(include=['number']).columns, key="scat2", index=1)
    fig3 = px.scatter(df, x=scatter_x, y=scatter_y, 
                     trendline="ols", title=f"Correlation: {scatter_y} vs {scatter_x}")
    st.plotly_chart(fig3, use_container_width=True)

with col4:
    st.subheader("🥧 Pie Chart")

    all_cols = df.columns.tolist()
    if len(all_cols) == 0:
        st.info("No columns available for pie chart")
    else:
        pie_col = st.selectbox("Pie Category", all_cols, key="pie_col")

        # if column is numeric, count frequencies; else use value_counts
        if pd.api.types.is_numeric_dtype(df[pie_col]):
            pie_data = df[pie_col].value_counts(dropna=False).reset_index()
            pie_data.columns = [pie_col, 'count']
        else:
            pie_data = df[pie_col].value_counts(dropna=False).reset_index()
            pie_data.columns = [pie_col, 'count']

        fig4 = px.pie(
            pie_data,
            names=pie_col,
            values='count',
            title=f"Distribution of {pie_col}"
        )
        st.plotly_chart(fig4, use_container_width=True)


# ROW 3: NEW ADVANCED CHARTS 🔥
col5, col6 = st.columns(2)
with col5:
    st.markdown("### 🌡️ **Heatmap** *(Correlation Matrix)*")
    numeric_cols = df.select_dtypes(include=['number']).columns
    if len(numeric_cols) > 1:
        corr = df[numeric_cols].corr()
        fig5 = px.imshow(corr, text_auto=True, aspect="auto", 
                        title="🔥 Variable Correlations", color_continuous_scale="RdBu_r")
        st.plotly_chart(fig5, use_container_width=True)
    else:
        st.info("Need 2+ numeric columns for heatmap")

with col6:
    st.markdown("### 📦 **Box Plot** *(Outliers & Distribution)*")
    box_y = st.selectbox("Box Y", df.select_dtypes(include=['number']).columns, key="box")
    box_x = st.selectbox("Box X", ["None"] + df.columns.tolist(), key="box_x", index=0)
    if box_x == "None":
        fig6 = px.box(df, y=box_y, title=f"Distribution: {box_y}")
    else:
        fig6 = px.box(df, x=box_x, y=box_y, title=f"{box_y} by {box_x}")
    st.plotly_chart(fig6, use_container_width=True)

# ROW 4: NEW ADVANCED CHARTS 🔥
col7, col8 = st.columns(2)
with col7:
    st.markdown("### 📉 **Histogram** *(Data Distribution)*")
    hist_col = st.selectbox("Histogram", df.select_dtypes(include=['number']).columns, key="hist")
    bins = st.slider("Bins", 10, 100, 30, key="bins")
    fig7 = px.histogram(df, x=hist_col, nbins=bins, 
                       title=f"Distribution: {hist_col}", marginal="box")
    st.plotly_chart(fig7, use_container_width=True)

with col8:
    st.markdown("### 🌍 **Violin Plot** *(Density + Outliers)*")
    violin_y = st.selectbox("Violin Y", df.select_dtypes(include=['number']).columns, key="violin_y")
    violin_x = st.selectbox("Violin X", ["None"] + df.columns.tolist(), key="violin_x", index=0)
    if violin_x == "None":
        fig8 = px.violin(df, y=violin_y, title=f"Density: {violin_y}")
    else:
        fig8 = px.violin(df, x=violin_x, y=violin_y, title=f"{violin_y} by {violin_x}")
    st.plotly_chart(fig8, use_container_width=True)

# Export
st.subheader("💾 Export")
csv = df.to_csv(index=False).encode('utf-8')
st.download_button("📥 Download Full CSV", csv, "dashboard_data.csv", "text/csv")
