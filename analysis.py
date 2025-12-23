"""
Data Analysis and Machine Learning Module

This module provides analysis functions and forecasting models for economic indicators.
"""

import pandas as pd
import numpy as np
from sklearn.linear_model import LinearRegression
from sklearn.preprocessing import StandardScaler
from typing import Dict, Tuple, Optional
import warnings
warnings.filterwarnings('ignore')


class EconomicAnalyzer:
    """Class for economic data analysis and forecasting."""
    
    def __init__(self):
        """Initialize the analyzer."""
        self.models = {}
        self.scalers = {}
    
    def calculate_correlation_matrix(self, df: pd.DataFrame, 
                                    indicators: list) -> pd.DataFrame:
        """
        Calculate correlation matrix for economic indicators.
        
        Args:
            df: DataFrame with economic data
            indicators: List of indicator column names
            
        Returns:
            Correlation matrix DataFrame
        """
        # Filter to only numeric indicator columns that exist
        available_indicators = [ind for ind in indicators if ind in df.columns]
        
        if not available_indicators:
            return pd.DataFrame()
        
        # Calculate correlation
        corr_data = df[available_indicators].corr()
        
        return corr_data
    
    def identify_growth_trends(self, df: pd.DataFrame, 
                               country: str, indicator: str) -> Dict:
        """
        Identify growth trends for a country and indicator.
        
        Args:
            df: DataFrame with economic data
            country: Country name
            indicator: Indicator column name
            
        Returns:
            Dictionary with trend analysis results
        """
        country_data = df[df['Country'] == country].copy()
        
        if country_data.empty or indicator not in country_data.columns:
            return {
                'trend': 'No Data',
                'avg_growth': 0,
                'volatility': 0,
                'direction': 'stable'
            }
        
        # Get non-null values
        values = country_data[[indicator, 'Year']].dropna()
        
        if len(values) < 2:
            return {
                'trend': 'Insufficient Data',
                'avg_growth': 0,
                'volatility': 0,
                'direction': 'stable'
            }
        
        values = values.sort_values('Year')
        value_series = values[indicator].values
        
        # Calculate growth rates
        growth_rates = np.diff(value_series) / value_series[:-1] * 100
        
        avg_growth = np.mean(growth_rates) if len(growth_rates) > 0 else 0
        volatility = np.std(growth_rates) if len(growth_rates) > 0 else 0
        
        # Determine trend direction
        if avg_growth > 2:
            direction = 'strong_growth'
            trend = 'Strong Growth'
        elif avg_growth > 0:
            direction = 'moderate_growth'
            trend = 'Moderate Growth'
        elif avg_growth > -2:
            direction = 'stable'
            trend = 'Stable'
        else:
            direction = 'decline'
            trend = 'Decline'
        
        return {
            'trend': trend,
            'avg_growth': round(avg_growth, 2),
            'volatility': round(volatility, 2),
            'direction': direction
        }
    
    def identify_economic_risks(self, df: pd.DataFrame, country: str) -> Dict:
        """
        Identify economic risks based on multiple indicators.
        
        Args:
            df: DataFrame with economic data
            country: Country name
            
        Returns:
            Dictionary with risk assessment
        """
        country_data = df[df['Country'] == country].copy()
        
        if country_data.empty:
            return {
                'risk_level': 'Unknown',
                'risks': [],
                'score': 0
            }
        
        risks = []
        risk_score = 0
        
        # Check inflation
        if 'INFLATION' in country_data.columns:
            recent_inflation = country_data['INFLATION'].dropna().tail(3).mean()
            if recent_inflation > 10:
                risks.append('High Inflation')
                risk_score += 3
            elif recent_inflation > 5:
                risks.append('Moderate Inflation')
                risk_score += 1
        
        # Check unemployment
        if 'UNEMPLOYMENT' in country_data.columns:
            recent_unemployment = country_data['UNEMPLOYMENT'].dropna().tail(3).mean()
            if recent_unemployment > 10:
                risks.append('High Unemployment')
                risk_score += 3
            elif recent_unemployment > 7:
                risks.append('Moderate Unemployment')
                risk_score += 1
        
        # Check GDP growth
        if 'GDP_GROWTH' in country_data.columns:
            recent_gdp_growth = country_data['GDP_GROWTH'].dropna().tail(3).mean()
            if recent_gdp_growth < -2:
                risks.append('Negative GDP Growth')
                risk_score += 3
            elif recent_gdp_growth < 1:
                risks.append('Low GDP Growth')
                risk_score += 1
        
        # Determine risk level
        if risk_score >= 6:
            risk_level = 'High'
        elif risk_score >= 3:
            risk_level = 'Medium'
        elif risk_score >= 1:
            risk_level = 'Low'
        else:
            risk_level = 'Minimal'
            risks.append('No significant risks identified')
        
        return {
            'risk_level': risk_level,
            'risks': risks,
            'score': risk_score
        }
    
    def compare_country_groups(self, df: pd.DataFrame, 
                               indicator: str) -> pd.DataFrame:
        """
        Compare developed vs developing countries for an indicator.
        
        Args:
            df: DataFrame with economic data
            indicator: Indicator column name
            
        Returns:
            DataFrame with comparison statistics
        """
        if indicator not in df.columns:
            return pd.DataFrame()
        
        comparison = df.groupby('Classification')[indicator].agg([
            'mean', 'median', 'std', 'min', 'max'
        ]).reset_index()
        
        return comparison
    
    def prepare_forecast_data(self, df: pd.DataFrame, country: str, 
                             indicator: str) -> Tuple[np.ndarray, np.ndarray]:
        """
        Prepare data for forecasting.
        
        Args:
            df: DataFrame with economic data
            country: Country name
            indicator: Indicator column name
            
        Returns:
            Tuple of (X, y) arrays for training
        """
        country_data = df[df['Country'] == country].copy()
        
        if country_data.empty or indicator not in country_data.columns:
            return np.array([]), np.array([])
        
        # Get non-null values
        values = country_data[[indicator, 'Year']].dropna().sort_values('Year')
        
        if len(values) < 3:
            return np.array([]), np.array([])
        
        X = values['Year'].values.reshape(-1, 1)
        y = values[indicator].values
        
        return X, y
    
    def train_forecast_model(self, X: np.ndarray, y: np.ndarray, 
                            country: str, indicator: str) -> LinearRegression:
        """
        Train a linear regression model for forecasting.
        
        Args:
            X: Feature array (years)
            y: Target array (indicator values)
            country: Country name
            indicator: Indicator name
            
        Returns:
            Trained LinearRegression model
        """
        if len(X) == 0 or len(y) == 0:
            return None
        
        model = LinearRegression()
        model.fit(X, y)
        
        # Store model
        key = f"{country}_{indicator}"
        self.models[key] = model
        
        return model
    
    def forecast(self, model: LinearRegression, last_year: int, 
                years_ahead: int = 5) -> pd.DataFrame:
        """
        Generate forecasts for future years.
        
        Args:
            model: Trained LinearRegression model
            last_year: Last year in the data
            years_ahead: Number of years to forecast
            
        Returns:
            DataFrame with forecasted values
        """
        if model is None:
            return pd.DataFrame(columns=['Year', 'Forecast'])
        
        future_years = np.array(range(last_year + 1, last_year + years_ahead + 1)).reshape(-1, 1)
        forecasts = model.predict(future_years)
        
        forecast_df = pd.DataFrame({
            'Year': future_years.flatten(),
            'Forecast': forecasts
        })
        
        return forecast_df
    
    def calculate_kpis(self, df: pd.DataFrame, country: Optional[str] = None, 
                      year: Optional[int] = None) -> Dict:
        """
        Calculate Key Performance Indicators.
        
        Args:
            df: DataFrame with economic data
            country: Optional country filter
            year: Optional year filter (uses latest if None)
            
        Returns:
            Dictionary with KPI values
        """
        data = df.copy()
        
        if country:
            data = data[data['Country'] == country]
        
        if year:
            data = data[data['Year'] == year]
        else:
            # Use latest available year
            if not data.empty:
                latest_year = data['Year'].max()
                data = data[data['Year'] == latest_year]
        
        kpis = {}
        
        # GDP
        if 'GDP' in data.columns:
            gdp = data['GDP'].dropna()
            kpis['GDP'] = gdp.mean() if not gdp.empty else 0
        
        # GDP Growth
        if 'GDP_GROWTH' in data.columns:
            gdp_growth = data['GDP_GROWTH'].dropna()
            kpis['GDP_GROWTH'] = gdp_growth.mean() if not gdp_growth.empty else 0
        
        # Inflation
        if 'INFLATION' in data.columns:
            inflation = data['INFLATION'].dropna()
            kpis['INFLATION'] = inflation.mean() if not inflation.empty else 0
        
        # Unemployment
        if 'UNEMPLOYMENT' in data.columns:
            unemployment = data['UNEMPLOYMENT'].dropna()
            kpis['UNEMPLOYMENT'] = unemployment.mean() if not unemployment.empty else 0
        
        # Population
        if 'POPULATION' in data.columns:
            population = data['POPULATION'].dropna()
            kpis['POPULATION'] = population.mean() if not population.empty else 0
        
        return kpis

