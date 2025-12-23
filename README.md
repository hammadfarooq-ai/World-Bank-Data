# 🌍 World Bank Finance & Business Data Analysis Dashboard

A comprehensive, interactive web application for analyzing global economic and financial indicators using World Bank Open Data. This portfolio-ready project provides real-time insights, trend analysis, risk assessment, and machine learning-powered forecasting.

![Python](https://img.shields.io/badge/Python-3.8+-blue.svg)
![Streamlit](https://img.shields.io/badge/Streamlit-1.28.0-red.svg)
![License](https://img.shields.io/badge/License-MIT-green.svg)

## 📋 Table of Contents

- [Overview](#overview)
- [Features](#features)
- [Tech Stack](#tech-stack)
- [Installation](#installation)
- [Usage](#usage)
- [Data Sources](#data-sources)
- [Project Structure](#project-structure)
- [Business Insights](#business-insights)
- [Screenshots](#screenshots)
- [Contributing](#contributing)
- [License](#license)

## 🎯 Overview

This application is a professional-grade dashboard that enables users to:

- **Analyze** global economic indicators across multiple countries and time periods
- **Visualize** trends using interactive charts and graphs
- **Compare** economic performance between developed and developing countries
- **Assess** economic risks and identify growth opportunities
- **Forecast** future economic trends using machine learning models

The application fetches real-time data from the World Bank Open Data API and provides a modern, user-friendly interface for comprehensive economic analysis.

## ✨ Features

### 📊 Dashboard Features

1. **Key Performance Indicators (KPIs)**
   - Real-time display of GDP, GDP Growth, Inflation, Unemployment, and Population
   - Country and year-specific filtering
   - Formatted values with appropriate units (Billions, Millions, Percentages)

2. **Interactive Visualizations**
   - **Line Charts**: Time series analysis showing economic trends over time
   - **Bar Charts**: Country comparison for specific indicators and years
   - **Heatmaps**: Correlation matrix between different economic indicators
   - All charts are interactive with hover tooltips and zoom capabilities

3. **Country Comparison**
   - Compare multiple countries side-by-side
   - Developed vs Developing countries analysis
   - Statistical summaries (mean, median, standard deviation)

4. **Risk Analysis**
   - Automated risk assessment based on multiple economic indicators
   - Risk level classification (High, Medium, Low, Minimal)
   - Growth trend identification
   - Risk factor identification

5. **Machine Learning Forecasting**
   - Linear Regression model for predicting future economic trends
   - 5-year forecasts for selected indicators
   - Model performance metrics (R² score)
   - Visual comparison of historical data and forecasts

### 🔧 Technical Features

- **Data Fetching**: Direct integration with World Bank API using `wbgapi`
- **Data Cleaning**: Automatic handling of missing values and outliers
- **Caching**: Efficient data management with session state
- **Responsive Design**: Modern, colorful UI that works on different screen sizes
- **Error Handling**: Graceful error handling for API failures and missing data

## 🛠️ Tech Stack

### Core Technologies

- **Python 3.8+**: Programming language
- **Streamlit 1.28.0**: Web application framework
- **Pandas 2.1.3**: Data manipulation and analysis
- **NumPy 1.26.2**: Numerical computing
- **Plotly 5.18.0**: Interactive visualizations
- **Scikit-learn 1.3.2**: Machine learning models
- **wbgapi 1.0.9**: World Bank API client

### Libraries Used

- `requests`: HTTP library for API calls
- `wbgapi`: Official World Bank API Python client

## 📦 Installation

### Prerequisites

- Python 3.8 or higher
- pip (Python package manager)
- Internet connection (for fetching data from World Bank API)

### Step-by-Step Installation

1. **Clone or download this repository**
   ```bash
   cd "D:\Projects\World Bank Data"
   ```

2. **Create a virtual environment (recommended)**
   ```bash
   python -m venv venv
   
   # On Windows
   venv\Scripts\activate
   
   # On macOS/Linux
   source venv/bin/activate
   ```

3. **Install dependencies**
   ```bash
   pip install -r requirements.txt
   ```

4. **Verify installation**
   ```bash
   python -c "import streamlit; import pandas; import plotly; print('All packages installed successfully!')"
   ```

## 🚀 Usage

### Running the Application

1. **Activate your virtual environment** (if using one)
   ```bash
   # Windows
   venv\Scripts\activate
   
   # macOS/Linux
   source venv/bin/activate
   ```

2. **Launch the Streamlit app**
   ```bash
   streamlit run app.py
   ```

3. **Access the dashboard**
   - The application will automatically open in your default web browser
   - If not, navigate to `http://localhost:8501`

### Using the Dashboard

1. **Load Data**
   - Use the sidebar to select countries (default: first 10 countries)
   - Choose a year range (default: 2000-2023)
   - Click "🔄 Load Data" button
   - Wait for data to be fetched from World Bank API (may take 30-60 seconds)

2. **Explore Features**
   - **Overview & KPIs Tab**: View key metrics for selected country and year
   - **Trends & Charts Tab**: Analyze time series, compare countries, view correlations
   - **Country Comparison Tab**: Compare developed vs developing countries
   - **Risk Analysis Tab**: Assess economic risks for specific countries
   - **ML Forecasting Tab**: Generate 5-year economic forecasts

3. **Customize Analysis**
   - Select specific indicators to focus on
   - Enable/disable forecasting and risk analysis
   - Filter by country, year, and indicator

## 📊 Data Sources

### World Bank Open Data API

All data is fetched from the [World Bank Open Data](https://data.worldbank.org) API using the following indicators:

| Indicator | Code | Description |
|-----------|------|-------------|
| **GDP** | `NY.GDP.MKTP.CD` | GDP (current US$) |
| **GDP Growth** | `NY.GDP.MKTP.KD.ZG` | GDP growth (annual %) |
| **Inflation** | `FP.CPI.TOTL.ZG` | Inflation, consumer prices (annual %) |
| **Unemployment** | `SL.UEM.TOTL.ZS` | Unemployment, total (% of total labor force) |
| **Population** | `SP.POP.TOTL` | Population, total |

### Countries Included

The application includes data for 30 major economies:

**Developed Countries:**
- United States, Japan, Germany, United Kingdom, France, Italy, Canada, South Korea, Australia, Spain, Netherlands, Switzerland, Sweden, Belgium

**Developing Countries:**
- China, India, Brazil, Russia, Mexico, Indonesia, Saudi Arabia, Turkey, Argentina, Poland, Thailand, Nigeria, South Africa, Egypt, Pakistan, Bangladesh

## 📁 Project Structure

```
world_bank_dashboard/
│
├── app.py                 # Main Streamlit application
├── data_loader.py         # World Bank API data fetching module
├── analysis.py            # Data analysis and ML forecasting module
├── requirements.txt       # Python dependencies
└── README.md             # Project documentation
```

### File Descriptions

- **`app.py`**: Main application file containing the Streamlit dashboard UI, visualizations, and user interactions
- **`data_loader.py`**: Handles fetching, cleaning, and processing data from World Bank API
- **`analysis.py`**: Contains analysis functions, risk assessment, and machine learning forecasting models
- **`requirements.txt`**: Lists all Python package dependencies with versions
- **`README.md`**: Comprehensive project documentation

## 💡 Business Insights

### Key Use Cases

1. **Economic Research**
   - Analyze long-term economic trends across countries
   - Identify patterns and correlations between indicators
   - Compare economic performance of different regions

2. **Risk Assessment**
   - Evaluate economic stability of countries
   - Identify potential risks (high inflation, unemployment, negative growth)
   - Make informed investment or business decisions

3. **Forecasting**
   - Predict future economic trends using ML models
   - Plan for economic scenarios
   - Support strategic decision-making

4. **Comparative Analysis**
   - Compare developed vs developing economies
   - Benchmark country performance
   - Identify best practices and opportunities

### Insights Provided

- **Growth Trends**: Identify countries with strong, moderate, or declining growth
- **Risk Factors**: Highlight countries with high inflation, unemployment, or negative growth
- **Correlations**: Understand relationships between different economic indicators
- **Forecasts**: Predict future economic performance based on historical trends

## 🎨 UI/UX Features

- **Modern Design**: Clean, colorful interface with gradient accents
- **Responsive Layout**: Works on different screen sizes
- **Interactive Charts**: Plotly-powered visualizations with hover tooltips
- **Dark/Light Friendly**: Charts adapt to different themes
- **User-Friendly**: Intuitive navigation with tabs and filters
- **Real-Time Updates**: Dynamic data loading and visualization

## 🤖 Machine Learning

### Forecasting Model

The application uses **Linear Regression** to forecast economic indicators:

- **Algorithm**: Linear Regression (from Scikit-learn)
- **Forecast Period**: 5 years ahead
- **Metrics**: R² score for model evaluation
- **Visualization**: Historical data + forecasted values on same chart

### Model Performance

- The model fits a linear trend to historical data
- R² score indicates how well the model explains the variance in data
- Higher R² scores (closer to 1.0) indicate better fit
- Forecasts are most reliable for indicators with consistent trends

## 🔍 Troubleshooting

### Common Issues

1. **Data Loading Fails**
   - Check internet connection
   - Verify World Bank API is accessible
   - Try selecting fewer countries or a smaller year range

2. **Missing Data**
   - Some indicators may not be available for all countries/years
   - This is normal - the application handles missing data gracefully

3. **Slow Performance**
   - Loading data for many countries/years may take time
   - Consider selecting fewer countries for faster loading

4. **Import Errors**
   - Ensure all dependencies are installed: `pip install -r requirements.txt`
   - Verify Python version is 3.8 or higher

## 📝 Notes

- **Data Availability**: Not all indicators are available for all countries and years
- **API Limits**: World Bank API may have rate limits for frequent requests
- **Forecasting Accuracy**: ML forecasts are based on historical trends and may not account for unexpected events
- **Data Updates**: World Bank data is updated periodically; latest data may vary

## 🚀 Future Enhancements

Potential improvements for future versions:

- [ ] Additional economic indicators
- [ ] More advanced ML models (ARIMA, LSTM)
- [ ] Export functionality (PDF reports, CSV downloads)
- [ ] User authentication and saved preferences
- [ ] Real-time data updates
- [ ] Additional visualization types
- [ ] Country grouping by region
- [ ] Custom indicator calculations

## 📄 License

This project is open source and available under the MIT License.

## 🙏 Acknowledgments

- **World Bank**: For providing open access to economic data
- **Streamlit**: For the excellent web framework
- **Plotly**: For beautiful interactive visualizations
- **Scikit-learn**: For machine learning capabilities

## 📧 Contact

For questions, suggestions, or issues, please open an issue on the repository or contact the project maintainer.

---

**Built with ❤️ using Python, Streamlit, and World Bank Open Data**

*Last Updated: 2024*

