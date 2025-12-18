# ✈️ Flight Analytics Dashboard

A comprehensive, professional Streamlit dashboard for analyzing flight data with interactive visualizations and insights.

## 🌟 Features

### 📊 Key Performance Indicators
- Total flights count
- Average arrival delay
- On-time performance rate
- Cancellation rate
- Average flight distance

### 🏢 Airline Analysis
- Average delay comparison by airline
- On-time performance rankings
- Market share analysis (flight volume)
- Airline performance metrics

### 📅 Temporal Patterns
- Monthly flight volume trends
- Day-of-week patterns
- Hourly departure distributions
- Delay heatmaps by time periods

### 🗺️ Route & Geographic Analysis
- Top routes by flight volume
- Distance vs delay correlations
- Busiest airports analysis
- Airport delay performance

### ⏰ Delay Analysis
- Delay distribution histograms
- Delay status breakdowns
- Delay causes analysis (when available)
- Hourly delay patterns

### 📖 Interactive Story Mode
- Guided narrative through your data
- Chapter-based exploration
- Stakeholder-specific insights
- Actionable recommendations
- Executive summary with key findings

### 📈 Advanced Performance Metrics
- Airline performance summary tables
- Correlation analysis
- Flight efficiency metrics
- Monthly performance trends

## 🚀 Quick Start

### Option 1: Using the Runner Script
```bash
python run_dashboard.py
```

### Option 2: Direct Streamlit Command
```bash
streamlit run flight_dashboard.py
```

### Option 3: Custom Port
```bash
streamlit run flight_dashboard.py --server.port 8502
```

## 📋 Requirements

Install the required packages:
```bash
pip install -r requirements.txt
```

Required packages:
- streamlit
- pandas
- numpy
- matplotlib
- seaborn
- plotly
- scikit-learn

## 📁 File Structure

```
lab14-flight-dashboard-main/
├── flight_dashboard.py      # Main dashboard application
├── run_dashboard.py         # Dashboard runner script
├── requirements.txt         # Python dependencies
├── cleaned_data/
│   └── cleaned_flight_data.csv  # Your flight dataset
└── README_Dashboard.md      # This file
```

## 🎛️ Dashboard Navigation

The dashboard is organized into 6 main tabs:

1. **📖 Story Mode** - Interactive guided tour through your data insights
2. **🏢 Airline Analysis** - Compare airline performance and market share
3. **📅 Temporal Patterns** - Explore time-based flight patterns
4. **🗺️ Route Analysis** - Analyze routes and geographic patterns
5. **⏰ Delay Analysis** - Deep dive into delay patterns and causes
6. **📈 Performance Metrics** - Advanced analytics and correlations

## 🔍 Interactive Filters

Use the sidebar filters to customize your analysis:
- **Airline Filter** - Focus on specific airlines
- **Month Filter** - Analyze seasonal patterns
- **Delay Status Filter** - Filter by delay categories

## 📊 Visualization Types

The dashboard includes various professional visualizations:
- Interactive bar charts and line plots
- Pie charts for distributions
- Heatmaps for pattern analysis
- Scatter plots for correlations
- Area charts for trends
- Multi-axis plots for complex metrics

## 💡 Tips for Best Experience

1. **Use Filters** - Apply sidebar filters to focus on specific segments
2. **Hover for Details** - Hover over charts for detailed information
3. **Full Screen** - Click the expand icon on charts for full-screen view
4. **Export Data** - Use Plotly's built-in export features for charts
5. **Responsive Design** - Dashboard works on desktop and tablet devices

## 🔧 Customization

To customize the dashboard:
1. Modify the `flight_dashboard.py` file
2. Add new visualizations in the respective tab functions
3. Update filters in the sidebar section
4. Customize styling in the CSS section

## 📈 Data Requirements

The dashboard expects a CSV file with these key columns:
- AIRLINE, ARRIVAL_DELAY, DEPARTURE_DELAY
- DATE, MONTH, DAY_OF_WEEK
- ORIGIN_AIRPORT, DESTINATION_AIRPORT
- DISTANCE, CANCELLED, Delay_Status
- Route, SCHEDULED_DEPARTURE

## 🐛 Troubleshooting

**Dashboard won't start:**
- Check if all requirements are installed
- Ensure the CSV file path is correct
- Verify Python version compatibility

**Charts not displaying:**
- Check browser compatibility
- Clear browser cache
- Try a different browser

**Performance issues:**
- The dashboard samples large datasets for performance
- Consider filtering data for faster loading

## 🎯 Use Cases

Perfect for:
- Flight operations analysis
- Airline performance benchmarking
- Route optimization studies
- Delay pattern identification
- Operational efficiency reporting
- Executive dashboards
- Data-driven decision making

---

**Enjoy exploring your flight data with this professional analytics dashboard!** ✈️📊