"""
World Bank Data Loader Module

This module handles fetching and cleaning data from the World Bank Open Data API.
"""

import pandas as pd
import numpy as np
import wbgapi as wb
from typing import List, Dict, Optional
import warnings
warnings.filterwarnings('ignore')


class WorldBankDataLoader:
    """Class to fetch and process World Bank data."""
    
    # World Bank indicator codes
    INDICATORS = {
        'GDP': 'NY.GDP.MKTP.CD',  # GDP (current US$)
        'GDP_GROWTH': 'NY.GDP.MKTP.KD.ZG',  # GDP growth (annual %)
        'INFLATION': 'FP.CPI.TOTL.ZG',  # Inflation, consumer prices (annual %)
        'UNEMPLOYMENT': 'SL.UEM.TOTL.ZS',  # Unemployment, total (% of total labor force)
        'POPULATION': 'SP.POP.TOTL'  # Population, total
    }
    
    # Country codes for major economies (mix of developed and developing)
    MAJOR_COUNTRIES = {
        'United States': 'USA',
        'China': 'CHN',
        'Japan': 'JPN',
        'Germany': 'DEU',
        'India': 'IND',
        'United Kingdom': 'GBR',
        'France': 'FRA',
        'Italy': 'ITA',
        'Brazil': 'BRA',
        'Canada': 'CAN',
        'South Korea': 'KOR',
        'Russia': 'RUS',
        'Australia': 'AUS',
        'Spain': 'ESP',
        'Mexico': 'MEX',
        'Indonesia': 'IDN',
        'Netherlands': 'NLD',
        'Saudi Arabia': 'SAU',
        'Turkey': 'TUR',
        'Switzerland': 'CHE',
        'Argentina': 'ARG',
        'Poland': 'POL',
        'Sweden': 'SWE',
        'Belgium': 'BEL',
        'Thailand': 'THA',
        'Nigeria': 'NGA',
        'South Africa': 'ZAF',
        'Egypt': 'EGY',
        'Pakistan': 'PAK',
        'Bangladesh': 'BGD'
    }
    
    # Classification of countries (simplified)
    DEVELOPED_COUNTRIES = [
        'USA', 'JPN', 'DEU', 'GBR', 'FRA', 'ITA', 'CAN', 'KOR', 'AUS', 
        'ESP', 'NLD', 'CHE', 'SWE', 'BEL'
    ]
    
    DEVELOPING_COUNTRIES = [
        'CHN', 'IND', 'BRA', 'RUS', 'MEX', 'IDN', 'SAU', 'TUR', 'ARG', 
        'POL', 'THA', 'NGA', 'ZAF', 'EGY', 'PAK', 'BGD'
    ]
    
    def __init__(self):
        """Initialize the data loader."""
        self.data_cache = {}
    
    def fetch_indicator_data(self, indicator_code: str, countries: List[str], 
                            start_year: int = 2000, end_year: int = 2023) -> pd.DataFrame:
        """
        Fetch data for a specific indicator.
        
        Args:
            indicator_code: World Bank indicator code
            countries: List of country codes
            start_year: Start year for data
            end_year: End year for data
            
        Returns:
            DataFrame with country, year, and value columns
        """
        try:
            # Fetch data using wbgapi
            data = wb.data.DataFrame(
                indicator_code,
                countries,
                time=range(start_year, end_year + 1),
                labels=True
            )
            
            if data.empty:
                return pd.DataFrame(columns=['Country', 'Year', 'Value'])
            
            # Reshape data
            data = data.reset_index()
            
            # Handle different column name formats from wbgapi
            id_col = 'economy' if 'economy' in data.columns else data.columns[0]
            
            data = data.melt(
                id_vars=[id_col],
                var_name='Year',
                value_name='Value'
            )
            data.columns = ['Country', 'Year', 'Value']
            
            # Convert Year to int, handling string years
            try:
                data['Year'] = pd.to_numeric(data['Year'], errors='coerce').astype('Int64')
                data = data.dropna(subset=['Year'])
                data['Year'] = data['Year'].astype(int)
            except:
                # Fallback if year conversion fails
                pass
            
            return data
            
        except Exception as e:
            print(f"Error fetching data for {indicator_code}: {str(e)}")
            return pd.DataFrame(columns=['Country', 'Year', 'Value'])
    
    def fetch_all_indicators(self, countries: List[str], 
                            start_year: int = 2000, end_year: int = 2023) -> Dict[str, pd.DataFrame]:
        """
        Fetch data for all indicators.
        
        Args:
            countries: List of country codes
            start_year: Start year for data
            end_year: End year for data
            
        Returns:
            Dictionary with indicator names as keys and DataFrames as values
        """
        all_data = {}
        
        for indicator_name, indicator_code in self.INDICATORS.items():
            print(f"Fetching {indicator_name} data...")
            df = self.fetch_indicator_data(indicator_code, countries, start_year, end_year)
            all_data[indicator_name] = df
        
        return all_data
    
    def clean_data(self, df: pd.DataFrame) -> pd.DataFrame:
        """
        Clean the data by handling missing values and outliers.
        
        Args:
            df: Input DataFrame
            
        Returns:
            Cleaned DataFrame
        """
        if df.empty:
            return df
        
        # Remove rows with missing values
        df_clean = df.dropna(subset=['Value'])
        
        # Remove extreme outliers (values beyond 3 standard deviations)
        if len(df_clean) > 0:
            mean = df_clean['Value'].mean()
            std = df_clean['Value'].std()
            if not pd.isna(std) and std > 0:
                df_clean = df_clean[
                    (df_clean['Value'] >= mean - 3*std) & 
                    (df_clean['Value'] <= mean + 3*std)
                ]
        
        return df_clean.reset_index(drop=True)
    
    def merge_all_data(self, all_data: Dict[str, pd.DataFrame]) -> pd.DataFrame:
        """
        Merge all indicator data into a single DataFrame.
        
        Args:
            all_data: Dictionary of indicator DataFrames
            
        Returns:
            Merged DataFrame with all indicators
        """
        merged = None
        
        for indicator_name, df in all_data.items():
            df_clean = self.clean_data(df.copy())
            df_clean = df_clean.rename(columns={'Value': indicator_name})
            
            if merged is None:
                merged = df_clean
            else:
                merged = pd.merge(
                    merged, 
                    df_clean, 
                    on=['Country', 'Year'], 
                    how='outer'
                )
        
        return merged if merged is not None else pd.DataFrame()
    
    def get_country_classification(self, country_name_or_code: str) -> str:
        """
        Get classification of a country (Developed/Developing).
        
        Args:
            country_name_or_code: Country name or code
            
        Returns:
            'Developed' or 'Developing'
        """
        # Create reverse mapping from country names to codes
        name_to_code = {v: k for k, v in self.MAJOR_COUNTRIES.items()}
        
        # Check if it's a country code
        if country_name_or_code in self.DEVELOPED_COUNTRIES:
            return 'Developed'
        elif country_name_or_code in self.DEVELOPING_COUNTRIES:
            return 'Developing'
        # Check if it's a country name
        elif country_name_or_code in name_to_code:
            code = name_to_code[country_name_or_code]
            if code in self.DEVELOPED_COUNTRIES:
                return 'Developed'
            elif code in self.DEVELOPING_COUNTRIES:
                return 'Developing'
        
        return 'Unknown'
    
    def load_data(self, selected_countries: Optional[List[str]] = None,
                  start_year: int = 2000, end_year: int = 2023) -> pd.DataFrame:
        """
        Main method to load and process all data.
        
        Args:
            selected_countries: List of country codes to fetch. If None, uses all major countries.
            start_year: Start year for data
            end_year: End year for data
            
        Returns:
            Complete merged DataFrame with all indicators
        """
        if selected_countries is None:
            selected_countries = list(self.MAJOR_COUNTRIES.values())
        
        print("Fetching data from World Bank API...")
        all_data = self.fetch_all_indicators(selected_countries, start_year, end_year)
        
        print("Merging and cleaning data...")
        merged_data = self.merge_all_data(all_data)
        
        # Add country classification
        if not merged_data.empty:
            merged_data['Classification'] = merged_data['Country'].apply(
                lambda x: self.get_country_classification(x)
            )
        
        return merged_data

