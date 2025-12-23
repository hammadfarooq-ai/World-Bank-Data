"""
World Bank Finance & Business Data Analysis Dashboard

A comprehensive Streamlit application for analyzing global economic indicators
using World Bank Open Data.
"""

import streamlit as st
import pandas as pd
import numpy as np
import plotly.graph_objects as go
import plotly.express as px
from plotly.subplots import make_subplots
import time
from data_loader import WorldBankDataLoader
from analysis import EconomicAnalyzer

# Page configuration
st.set_page_config(
    page_title="World Bank Economic Dashboard",
    page_icon="🌍",
    layout="wide",
    initial_sidebar_state="expanded"
)

# Custom CSS for modern, colorful UI
st.markdown("""
    <style>
    .main-header {
        font-size: 3rem;
        font-weight: bold;
        background: linear-gradient(90deg, #667eea 0%, #764ba2 100%);
        -webkit-background-clip: text;
        -webkit-text-fill-color: transparent;
        text-align: center;
        margin-bottom: 2rem;
    }
    .kpi-card {
        background: linear-gradient(135deg, #667eea 0%, #764ba2 100%);
        padding: 1.5rem;
        border-radius: 10px;
        color: white;
        text-align: center;
        box-shadow: 0 4px 6px rgba(0, 0, 0, 0.1);
    }
    .stMetric {
        background-color: #f0f2f6;
        padding: 1rem;
        border-radius: 10px;
    }
    </style>
""", unsafe_allow_html=True)

# Initialize session state
if 'data' not in st.session_state:
    st.session_state.data = None
if 'data_loader' not in st.session_state:
    st.session_state.data_loader = WorldBankDataLoader()
if 'analyzer' not in st.session_state:
    st.session_state.analyzer = EconomicAnalyzer()

# Header
st.markdown('<h1 class="main-header">🌍 World Bank Economic Dashboard</h1>', unsafe_allow_html=True)
st.markdown("---")

# Sidebar for filters
with st.sidebar:
    st.header("⚙️ Filters & Controls")
    
    # Country selection
    st.subheader("Select Countries")
    all_countries = list(st.session_state.data_loader.MAJOR_COUNTRIES.keys())
    selected_countries = st.multiselect(
        "Choose countries to analyze:",
        all_countries,
        default=all_countries[:10]  # Default to first 10 countries
    )
    
    # Year range selection
    st.subheader("Year Range")
    col1, col2 = st.columns(2)
    with col1:
        start_year = st.number_input("Start Year", min_value=1960, max_value=2023, value=2000)
    with col2:
        end_year = st.number_input("End Year", min_value=1960, max_value=2023, value=2023)
    
    # Load data button
    st.markdown("---")
    load_data = st.button("🔄 Load Data", type="primary", use_container_width=True)
    
    # Indicator selection
    st.subheader("Select Indicators")
    indicators = {
        'GDP': 'GDP',
        'GDP Growth': 'GDP_GROWTH',
        'Inflation': 'INFLATION',
        'Unemployment': 'UNEMPLOYMENT',
        'Population': 'POPULATION'
    }
    selected_indicators = st.multiselect(
        "Choose indicators:",
        list(indicators.keys()),
        default=list(indicators.keys())
    )
    
    # Analysis options
    st.markdown("---")
    st.subheader("Analysis Options")
    show_forecast = st.checkbox("Enable ML Forecasting", value=True)
    show_risk_analysis = st.checkbox("Show Risk Analysis", value=True)
    compare_groups = st.checkbox("Compare Developed vs Developing", value=True)

# Main content area
if load_data or st.session_state.data is not None:
    if load_data:
        with st.spinner("Fetching data from World Bank API... This may take a minute."):
            if selected_countries:
                country_codes = [st.session_state.data_loader.MAJOR_COUNTRIES[c] for c in selected_countries]
                st.session_state.data = st.session_state.data_loader.load_data(
                    selected_countries=country_codes,
                    start_year=start_year,
                    end_year=end_year
                )
                st.success(f"✅ Data loaded successfully! {len(st.session_state.data)} records.")
            else:
                st.warning("⚠️ Please select at least one country.")
                st.stop()
    
    if st.session_state.data is not None and not st.session_state.data.empty:
        data = st.session_state.data
        
        # Tabs for different views
        tab1, tab2, tab3, tab4, tab5 = st.tabs([
            "📊 Overview & KPIs", 
            "📈 Trends & Charts", 
            "🌐 Country Comparison",
            "🔍 Risk Analysis",
            "🤖 ML Forecasting"
        ])
        
        # TAB 1: Overview & KPIs
        with tab1:
            st.header("📊 Economic Overview & Key Performance Indicators")
            
            # Country and year selector for KPIs
            col1, col2 = st.columns(2)
            with col1:
                kpi_country = st.selectbox(
                    "Select Country for KPIs:",
                    options=sorted(data['Country'].unique()),
                    index=0
                )
            with col2:
                available_years = sorted(data['Year'].unique(), reverse=True)
                kpi_year = st.selectbox(
                    "Select Year:",
                    options=available_years,
                    index=0
                )
            
            # Calculate KPIs
            kpis = st.session_state.analyzer.calculate_kpis(data, kpi_country, kpi_year)
            
            # Display KPI cards
            st.markdown("### Key Performance Indicators")
            kpi_cols = st.columns(5)
            
            kpi_config = [
                ('GDP', 'GDP', '$', 'B'),
                ('GDP Growth', 'GDP_GROWTH', '', '%'),
                ('Inflation', 'INFLATION', '', '%'),
                ('Unemployment', 'UNEMPLOYMENT', '', '%'),
                ('Population', 'POPULATION', '', '')
            ]
            
            for idx, (label, key, prefix, suffix) in enumerate(kpi_config):
                with kpi_cols[idx]:
                    value = kpis.get(key, 0)
                    if key == 'GDP' and value > 0:
                        display_value = f"{prefix}{value/1e12:.2f}T"
                    elif key == 'POPULATION' and value > 0:
                        display_value = f"{value/1e6:.2f}M"
                    else:
                        display_value = f"{prefix}{value:.2f}{suffix}"
                    
                    st.metric(
                        label=label,
                        value=display_value,
                        delta=None
                    )
            
            # Summary statistics
            st.markdown("---")
            st.subheader("📋 Data Summary")
            summary_cols = st.columns(2)
            
            with summary_cols[0]:
                st.markdown("**Dataset Information**")
                st.info(f"**Total Records:** {len(data)}  \n**Countries:** {data['Country'].nunique()}  \n**Years:** {data['Year'].min()} - {data['Year'].max()}")
            
            with summary_cols[1]:
                st.markdown("**Data Completeness**")
                completeness = {}
                for ind in ['GDP', 'GDP_GROWTH', 'INFLATION', 'UNEMPLOYMENT', 'POPULATION']:
                    if ind in data.columns:
                        completeness[ind] = (data[ind].notna().sum() / len(data) * 100)
                
                completeness_df = pd.DataFrame({
                    'Indicator': list(completeness.keys()),
                    'Completeness %': list(completeness.values())
                })
                st.dataframe(completeness_df, use_container_width=True, hide_index=True)
        
        # TAB 2: Trends & Charts
        with tab2:
            st.header("📈 Economic Trends & Visualizations")
            
            # Chart type selection
            chart_type = st.radio(
                "Select Chart Type:",
                ["Line Chart (Time Series)", "Bar Chart (Comparison)", "Heatmap (Correlation)"],
                horizontal=True
            )
            
            if chart_type == "Line Chart (Time Series)":
                st.subheader("Time Series Analysis")
                
                col1, col2 = st.columns(2)
                with col1:
                    line_countries = st.multiselect(
                        "Select Countries:",
                        options=sorted(data['Country'].unique()),
                        default=sorted(data['Country'].unique())[:5]
                    )
                with col2:
                    line_indicator = st.selectbox(
                        "Select Indicator:",
                        options=[k for k, v in indicators.items() if v in selected_indicators],
                        index=0
                    )
                
                if line_countries and line_indicator:
                    indicator_key = indicators[line_indicator]
                    
                    if indicator_key in data.columns:
                        fig = go.Figure()
                        
                        for country in line_countries:
                            country_data = data[
                                (data['Country'] == country) & 
                                (data[indicator_key].notna())
                            ].sort_values('Year')
                            
                            if not country_data.empty:
                                fig.add_trace(go.Scatter(
                                    x=country_data['Year'],
                                    y=country_data[indicator_key],
                                    mode='lines+markers',
                                    name=country,
                                    line=dict(width=2),
                                    marker=dict(size=6)
                                ))
                        
                        fig.update_layout(
                            title=f"{line_indicator} Over Time",
                            xaxis_title="Year",
                            yaxis_title=line_indicator,
                            hovermode='x unified',
                            template='plotly_white',
                            height=500,
                            legend=dict(
                                orientation="h",
                                yanchor="bottom",
                                y=1.02,
                                xanchor="right",
                                x=1
                            )
                        )
                        st.plotly_chart(fig, use_container_width=True)
            
            elif chart_type == "Bar Chart (Comparison)":
                st.subheader("Country Comparison")
                
                col1, col2 = st.columns(2)
                with col1:
                    bar_countries = st.multiselect(
                        "Select Countries:",
                        options=sorted(data['Country'].unique()),
                        default=sorted(data['Country'].unique())[:10]
                    )
                with col2:
                    bar_indicator = st.selectbox(
                        "Select Indicator:",
                        options=[k for k, v in indicators.items() if v in selected_indicators],
                        index=0
                    )
                    bar_year = st.selectbox(
                        "Select Year:",
                        options=sorted(data['Year'].unique(), reverse=True),
                        index=0
                    )
                
                if bar_countries and bar_indicator:
                    indicator_key = indicators[bar_indicator]
                    
                    if indicator_key in data.columns:
                        bar_data = data[
                            (data['Country'].isin(bar_countries)) & 
                            (data['Year'] == bar_year) &
                            (data[indicator_key].notna())
                        ].sort_values(indicator_key, ascending=False)
                        
                        if not bar_data.empty:
                            fig = px.bar(
                                bar_data,
                                x='Country',
                                y=indicator_key,
                                title=f"{bar_indicator} by Country ({bar_year})",
                                color=indicator_key,
                                color_continuous_scale='Viridis',
                                text=indicator_key
                            )
                            fig.update_traces(texttemplate='%{text:.2f}', textposition='outside')
                            fig.update_layout(
                                xaxis_title="Country",
                                yaxis_title=bar_indicator,
                                template='plotly_white',
                                height=500,
                                showlegend=False
                            )
                            fig.update_xaxes(tickangle=45)
                            st.plotly_chart(fig, use_container_width=True)
            
            elif chart_type == "Heatmap (Correlation)":
                st.subheader("Economic Indicators Correlation Matrix")
                
                indicator_keys = [indicators[k] for k in selected_indicators if indicators[k] in data.columns]
                
                if len(indicator_keys) > 1:
                    corr_matrix = st.session_state.analyzer.calculate_correlation_matrix(data, indicator_keys)
                    
                    if not corr_matrix.empty:
                        fig = px.imshow(
                            corr_matrix,
                            text_auto=True,
                            aspect="auto",
                            color_continuous_scale='RdBu',
                            title="Correlation Between Economic Indicators",
                            labels=dict(x="Indicator", y="Indicator", color="Correlation")
                        )
                        fig.update_layout(height=500)
                        st.plotly_chart(fig, use_container_width=True)
                        
                        # Interpretation
                        st.info("💡 **Interpretation:** Values close to 1 indicate strong positive correlation, "
                               "values close to -1 indicate strong negative correlation, "
                               "and values near 0 indicate weak or no correlation.")
        
        # TAB 3: Country Comparison
        with tab3:
            st.header("🌐 Country Comparison & Group Analysis")
            
            if compare_groups:
                st.subheader("Developed vs Developing Countries Comparison")
                
                comp_indicator = st.selectbox(
                    "Select Indicator for Comparison:",
                    options=[k for k, v in indicators.items() if v in selected_indicators],
                    index=0
                )
                
                indicator_key = indicators[comp_indicator]
                
                if indicator_key in data.columns:
                    comparison = st.session_state.analyzer.compare_country_groups(data, indicator_key)
                    
                    if not comparison.empty:
                        # Display comparison table
                        st.dataframe(comparison, use_container_width=True, hide_index=True)
                        
                        # Visualization
                        fig = go.Figure()
                        
                        for classification in comparison['Classification'].unique():
                            class_data = comparison[comparison['Classification'] == classification]
                            fig.add_trace(go.Bar(
                                name=classification,
                                x=['Mean', 'Median', 'Std Dev'],
                                y=[
                                    class_data['mean'].values[0],
                                    class_data['median'].values[0],
                                    class_data['std'].values[0]
                                ],
                                text=[
                                    f"{class_data['mean'].values[0]:.2f}",
                                    f"{class_data['median'].values[0]:.2f}",
                                    f"{class_data['std'].values[0]:.2f}"
                                ],
                                textposition='outside'
                            ))
                        
                        fig.update_layout(
                            title=f"{comp_indicator}: Developed vs Developing Countries",
                            xaxis_title="Statistic",
                            yaxis_title=comp_indicator,
                            barmode='group',
                            template='plotly_white',
                            height=500
                        )
                        st.plotly_chart(fig, use_container_width=True)
            
            # Individual country comparison
            st.subheader("Multi-Country Detailed Comparison")
            
            comp_countries = st.multiselect(
                "Select Countries to Compare:",
                options=sorted(data['Country'].unique()),
                default=sorted(data['Country'].unique())[:5]
            )
            
            if comp_countries:
                comp_data = data[data['Country'].isin(comp_countries)]
                
                # Create comparison table
                latest_year = comp_data['Year'].max()
                latest_data = comp_data[comp_data['Year'] == latest_year]
                
                comparison_table = latest_data[['Country'] + [indicators[k] for k in selected_indicators if indicators[k] in latest_data.columns]]
                st.dataframe(comparison_table, use_container_width=True, hide_index=True)
        
        # TAB 4: Risk Analysis
        with tab4:
            st.header("🔍 Economic Risk Analysis")
            
            if show_risk_analysis:
                risk_country = st.selectbox(
                    "Select Country for Risk Analysis:",
                    options=sorted(data['Country'].unique()),
                    index=0
                )
                
                risk_assessment = st.session_state.analyzer.identify_economic_risks(data, risk_country)
                
                # Risk level indicator
                risk_colors = {
                    'High': '🔴',
                    'Medium': '🟡',
                    'Low': '🟢',
                    'Minimal': '🟢',
                    'Unknown': '⚪'
                }
                
                risk_emoji = risk_colors.get(risk_assessment['risk_level'], '⚪')
                
                st.markdown(f"### Risk Level: {risk_emoji} **{risk_assessment['risk_level']}**")
                st.progress(risk_assessment['score'] / 9)  # Max score is 9
                
                # Risk factors
                st.subheader("Identified Risk Factors")
                for risk in risk_assessment['risks']:
                    st.write(f"- {risk}")
                
                # Trend analysis for the country
                st.subheader("Growth Trends")
                trend_cols = st.columns(len(selected_indicators))
                
                for idx, indicator_name in enumerate(selected_indicators):
                    with trend_cols[idx]:
                        indicator_key = indicators[indicator_name]
                        trend = st.session_state.analyzer.identify_growth_trends(
                            data, risk_country, indicator_key
                        )
                        st.metric(
                            label=indicator_name,
                            value=trend['trend'],
                            delta=f"{trend['avg_growth']:.2f}%"
                        )
        
        # TAB 5: ML Forecasting
        with tab5:
            st.header("🤖 Machine Learning Forecasting")
            
            if show_forecast:
                st.info("💡 This section uses Linear Regression to forecast economic indicators for the next 5 years.")
                
                col1, col2 = st.columns(2)
                with col1:
                    forecast_country = st.selectbox(
                        "Select Country:",
                        options=sorted(data['Country'].unique()),
                        index=0,
                        key='forecast_country'
                    )
                with col2:
                    forecast_indicator = st.selectbox(
                        "Select Indicator to Forecast:",
                        options=[k for k, v in indicators.items() if v in selected_indicators],
                        index=1,  # Default to GDP Growth
                        key='forecast_indicator'
                    )
                
                indicator_key = indicators[forecast_indicator]
                
                if indicator_key in data.columns:
                    # Prepare data
                    X, y = st.session_state.analyzer.prepare_forecast_data(
                        data, forecast_country, indicator_key
                    )
                    
                    if len(X) > 0 and len(y) > 0:
                        # Train model
                        model = st.session_state.analyzer.train_forecast_model(
                            X, y, forecast_country, indicator_key
                        )
                        
                        if model:
                            # Get historical data
                            country_data = data[
                                (data['Country'] == forecast_country) & 
                                (data[indicator_key].notna())
                            ].sort_values('Year')
                            
                            # Generate forecast
                            last_year = country_data['Year'].max()
                            forecast_df = st.session_state.analyzer.forecast(model, last_year, 5)
                            
                            # Create visualization
                            fig = go.Figure()
                            
                            # Historical data
                            fig.add_trace(go.Scatter(
                                x=country_data['Year'],
                                y=country_data[indicator_key],
                                mode='lines+markers',
                                name='Historical Data',
                                line=dict(color='blue', width=2),
                                marker=dict(size=6)
                            ))
                            
                            # Forecast
                            fig.add_trace(go.Scatter(
                                x=forecast_df['Year'],
                                y=forecast_df['Forecast'],
                                mode='lines+markers',
                                name='Forecast',
                                line=dict(color='red', width=2, dash='dash'),
                                marker=dict(size=6)
                            ))
                            
                            fig.update_layout(
                                title=f"{forecast_indicator} Forecast for {forecast_country}",
                                xaxis_title="Year",
                                yaxis_title=forecast_indicator,
                                hovermode='x unified',
                                template='plotly_white',
                                height=500,
                                legend=dict(
                                    orientation="h",
                                    yanchor="bottom",
                                    y=1.02,
                                    xanchor="right",
                                    x=1
                                )
                            )
                            st.plotly_chart(fig, use_container_width=True)
                            
                            # Forecast table
                            st.subheader("Forecasted Values")
                            forecast_display = forecast_df.copy()
                            forecast_display.columns = ['Year', f'{forecast_indicator} (Forecast)']
                            st.dataframe(forecast_display, use_container_width=True, hide_index=True)
                            
                            # Model metrics
                            predictions_historical = model.predict(X)
                            r2_score = model.score(X, y)
                            
                            st.info(f"📊 **Model R² Score:** {r2_score:.4f}  \n"
                                   f"*R² score indicates how well the model fits the data. "
                                   f"Values closer to 1.0 indicate better fit.*")
                    else:
                        st.warning(f"Insufficient data for forecasting {forecast_indicator} for {forecast_country}.")
            else:
                st.info("Enable ML Forecasting in the sidebar to use this feature.")
        
        # Footer
        st.markdown("---")
        st.markdown(
            """
            <div style='text-align: center; color: #666; padding: 2rem;'>
                <p>🌍 World Bank Economic Dashboard | Data Source: <a href='https://data.worldbank.org' target='_blank'>World Bank Open Data</a></p>
                <p>Built with Streamlit, Plotly, and Scikit-learn</p>
            </div>
            """,
            unsafe_allow_html=True
        )
    
    else:
        st.warning("⚠️ No data available. Please load data using the sidebar controls.")
else:
    # Welcome screen
    st.info("👈 **Welcome!** Please use the sidebar to select countries and year range, then click 'Load Data' to begin analysis.")
    
    st.markdown("""
    ### 📋 About This Dashboard
    
    This application provides comprehensive analysis of global economic indicators using World Bank Open Data.
    
    **Features:**
    - 📊 **KPI Dashboard**: Real-time economic indicators
    - 📈 **Interactive Charts**: Line charts, bar charts, and correlation heatmaps
    - 🌐 **Country Comparison**: Compare developed vs developing countries
    - 🔍 **Risk Analysis**: Identify economic risks and trends
    - 🤖 **ML Forecasting**: Predict future economic trends using Linear Regression
    
    **Data Sources:**
    - GDP (current US$)
    - GDP growth (annual %)
    - Inflation (consumer prices %)
    - Unemployment rate (%)
    - Population total
    
    **How to Use:**
    1. Select countries from the sidebar
    2. Choose year range
    3. Click "Load Data" to fetch data from World Bank API
    4. Explore different tabs for various analyses
    """)

