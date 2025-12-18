import streamlit as st
import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
import seaborn as sns
import plotly.express as px
import plotly.graph_objects as go
from plotly.subplots import make_subplots
from datetime import datetime
import warnings
warnings.filterwarnings('ignore')

# Page configuration
st.set_page_config(
    page_title="Flight Analytics Dashboard",
    page_icon="✈️",
    layout="wide",
    initial_sidebar_state="expanded"
)

# Custom CSS for professional styling
st.markdown("""
<style>
    .main-header {
        font-size: 3rem;
        color: #1f77b4;
        text-align: center;
        margin-bottom: 2rem;
        font-weight: bold;
    }
    .metric-card {
        background-color: #f0f2f6;
        padding: 1rem;
        border-radius: 10px;
        border-left: 5px solid #1f77b4;
    }
    .sidebar .sidebar-content {
        background-color: #f8f9fa;
    }
    .stSelectbox > div > div > select {
        background-color: white;
    }
</style>
""", unsafe_allow_html=True)

@st.cache_data
def load_data():
    """Load and preprocess the flight data"""
    df = pd.read_csv('cleaned_data/cleaned_flight_data.csv')
    df['DATE'] = pd.to_datetime(df['DATE'])
    df['MONTH_NAME'] = df['DATE'].dt.month_name()
    df['DAY_NAME'] = df['DATE'].dt.day_name()
    
    # Create time categories
    df['TIME_CATEGORY'] = pd.cut(df['SCHEDULED_DEPARTURE'], 
                                bins=[0, 600, 1200, 1800, 2400],
                                labels=['Early Morning', 'Morning', 'Afternoon', 'Evening'])
    
    return df

def main():
    # Load data
    df = load_data()
    
    # Main title
    st.markdown('<h1 class="main-header">✈️ Flight Analytics Dashboard</h1>', unsafe_allow_html=True)
    
    # Sidebar filters
    st.sidebar.header("🔍 Filters")
    
    # Airline filter
    airlines = ['All'] + sorted(df['AIRLINE'].unique().tolist())
    selected_airline = st.sidebar.selectbox("Select Airline", airlines)
    
    # Month filter
    months = ['All'] + sorted(df['MONTH_NAME'].unique().tolist(), key=lambda x: datetime.strptime(x, '%B').month)
    selected_month = st.sidebar.selectbox("Select Month", months)
    
    # Delay status filter
    delay_statuses = ['All'] + sorted(df['Delay_Status'].unique().tolist())
    selected_delay_status = st.sidebar.selectbox("Select Delay Status", delay_statuses)
    
    # Apply filters
    filtered_df = df.copy()
    if selected_airline != 'All':
        filtered_df = filtered_df[filtered_df['AIRLINE'] == selected_airline]
    if selected_month != 'All':
        filtered_df = filtered_df[filtered_df['MONTH_NAME'] == selected_month]
    if selected_delay_status != 'All':
        filtered_df = filtered_df[filtered_df['Delay_Status'] == selected_delay_status]
    
    # Key Metrics Row
    st.header("📊 Key Performance Indicators")
    col1, col2, col3, col4, col5 = st.columns(5)
    
    with col1:
        total_flights = len(filtered_df)
        st.metric("Total Flights", f"{total_flights:,}")
    
    with col2:
        avg_delay = filtered_df['ARRIVAL_DELAY'].mean()
        st.metric("Avg Arrival Delay", f"{avg_delay:.1f} min")
    
    with col3:
        on_time_rate = (filtered_df['Delay_Status'] == 'On Time / Early').mean() * 100
        st.metric("On-Time Rate", f"{on_time_rate:.1f}%")
    
    with col4:
        cancelled_rate = filtered_df['CANCELLED'].mean() * 100
        st.metric("Cancellation Rate", f"{cancelled_rate:.2f}%")
    
    with col5:
        avg_distance = filtered_df['DISTANCE'].mean()
        st.metric("Avg Distance", f"{avg_distance:.0f} miles")
    
    # Main dashboard content
    tab1, tab2, tab3, tab4, tab5, tab6 = st.tabs(["📖 Story Mode", "🏢 Airline Analysis", "� T emporal Patterns", "🗺️ Route Analysis", "⏰ Delay Analysis", "📈 Performance Metrics"])
    
    with tab1:
        story_mode(filtered_df)
    
    with tab2:
        airline_analysis(filtered_df)
    
    with tab3:
        temporal_analysis(filtered_df)
    
    with tab4:
        route_analysis(filtered_df)
    
    with tab5:
        delay_analysis(filtered_df)
    
    with tab6:
        performance_metrics(filtered_df)

def story_mode(df):
    """Interactive story mode that guides users through the data insights"""
    st.header("📖 Flight Data Story: Uncovering Aviation Insights")
    
    # Story navigation
    story_sections = [
        "🎬 Introduction",
        "📊 The Big Picture", 
        "🏆 Airline Champions & Challenges",
        "⏰ When Time Matters Most",
        "🗺️ Routes & Geography",
        "🚨 The Delay Dilemma",
        "🎯 Key Takeaways"
    ]
    
    selected_section = st.selectbox("Choose your story chapter:", story_sections)
    
    if selected_section == "🎬 Introduction":
        story_introduction(df)
    elif selected_section == "📊 The Big Picture":
        story_big_picture(df)
    elif selected_section == "🏆 Airline Champions & Challenges":
        story_airline_performance(df)
    elif selected_section == "⏰ When Time Matters Most":
        story_temporal_insights(df)
    elif selected_section == "🗺️ Routes & Geography":
        story_route_insights(df)
    elif selected_section == "🚨 The Delay Dilemma":
        story_delay_insights(df)
    elif selected_section == "🎯 Key Takeaways":
        story_conclusions(df)

def story_introduction(df):
    """Introduction to the flight data story"""
    st.markdown("""
    ## Welcome to the Flight Analytics Story! ✈️
    
    Imagine you're the head of aviation analytics at a major consulting firm. You've been tasked with 
    analyzing flight performance across the United States to identify patterns, inefficiencies, and 
    opportunities for improvement.
    
    **Your mission:** Uncover the hidden stories within flight data to help airlines, airports, and 
    passengers make better decisions.
    """)
    
    col1, col2, col3 = st.columns(3)
    
    with col1:
        st.info(f"""
        **📅 Time Period**  
        January 1-19, 2015  
        (19 days of data)
        """)
    
    with col2:
        st.info(f"""
        **✈️ Flight Volume**  
        {len(df):,} total flights  
        (~5,145 flights/day)
        """)
    
    with col3:
        st.info(f"""
        **🏢 Airlines Covered**  
        {df['AIRLINE'].nunique()} major carriers  
        Across {df['ORIGIN_AIRPORT'].nunique()} airports
        """)
    
    st.markdown("""
    ### 🎯 What We'll Discover Together:
    
    1. **Which airlines consistently deliver on their promises?**
    2. **When are you most likely to experience delays?**
    3. **Which routes are the most challenging for on-time performance?**
    4. **What are the hidden patterns in flight operations?**
    
    Let's embark on this data-driven journey to uncover the secrets of aviation performance!
    """)
    
    # Quick preview chart
    st.subheader("🔍 Quick Preview: The Delay Landscape")
    delay_dist = df['Delay_Status'].value_counts()
    fig = px.pie(values=delay_dist.values, names=delay_dist.index, 
                 title="Overall Flight Performance Distribution")
    fig.update_traces(textposition='inside', textinfo='percent+label')
    st.plotly_chart(fig, use_container_width=True)

def story_big_picture(df):
    """The big picture overview"""
    st.markdown("""
    ## 📊 Chapter 1: The Big Picture
    
    Before diving into specifics, let's establish the landscape of American aviation during our study period.
    """)
    
    # Key metrics with story context
    col1, col2, col3, col4 = st.columns(4)
    
    avg_delay = df['ARRIVAL_DELAY'].mean()
    on_time_rate = (df['Delay_Status'] == 'On Time / Early').mean() * 100
    total_distance = df['DISTANCE'].sum()
    avg_distance = df['DISTANCE'].mean()
    
    with col1:
        st.metric("Average Delay", f"{avg_delay:.1f} min", 
                 help="The typical passenger waits an extra 10 minutes")
    
    with col2:
        st.metric("On-Time Rate", f"{on_time_rate:.1f}%",
                 help="Only about half of flights arrive on schedule")
    
    with col3:
        st.metric("Total Miles Flown", f"{total_distance/1000000:.1f}M",
                 help="Equivalent to flying to the moon and back 200+ times")
    
    with col4:
        st.metric("Average Flight Distance", f"{avg_distance:.0f} miles",
                 help="About the distance from NYC to Denver")
    
    st.markdown("""
    ### 🤔 Initial Observations:
    
    **The Reality Check:** With only a 53.8% on-time rate, more than 4 out of 10 flights don't arrive as scheduled. 
    This represents a significant challenge for both airlines and passengers.
    
    **The Scale:** In just 19 days, airlines flew nearly 100,000 flights covering millions of miles. 
    Even small improvements in efficiency could have massive impacts.
    """)
    
    # Market share visualization
    st.subheader("🏢 Who Dominates the Skies?")
    
    airline_share = df['AIRLINE'].value_counts()
    airline_names = {
        'WN': 'Southwest', 'DL': 'Delta', 'AA': 'American', 'UA': 'United',
        'US': 'US Airways', 'B6': 'JetBlue', 'AS': 'Alaska', 'F9': 'Frontier',
        'NK': 'Spirit', 'VX': 'Virgin America', 'HA': 'Hawaiian', 'EV': 'ExpressJet',
        'MQ': 'Envoy Air', 'OO': 'SkyWest'
    }
    
    airline_share.index = [airline_names.get(code, code) for code in airline_share.index]
    
    fig = px.bar(x=airline_share.values, y=airline_share.index, orientation='h',
                 title="Market Share by Flight Volume",
                 labels={'x': 'Number of Flights', 'y': 'Airline'},
                 color=airline_share.values, color_continuous_scale='viridis')
    fig.update_layout(height=500, showlegend=False)
    st.plotly_chart(fig, use_container_width=True)
    
    st.markdown(f"""
    **Market Leader:** {airline_share.index[0]} dominates with {airline_share.iloc[0]:,} flights 
    ({airline_share.iloc[0]/len(df)*100:.1f}% market share).
    
    **The Competition:** The top 3 airlines control {(airline_share.iloc[:3].sum()/len(df)*100):.1f}% 
    of all flights, showing a concentrated market.
    """)

def story_airline_performance(df):
    """Airline performance story"""
    st.markdown("""
    ## 🏆 Chapter 2: Airline Champions & Challenges
    
    Not all airlines are created equal. Let's uncover who excels at on-time performance 
    and who struggles with delays.
    """)
    
    # Performance analysis
    airline_names = {
        'WN': 'Southwest', 'DL': 'Delta', 'AA': 'American', 'UA': 'United',
        'US': 'US Airways', 'B6': 'JetBlue', 'AS': 'Alaska', 'F9': 'Frontier',
        'NK': 'Spirit', 'VX': 'Virgin America', 'HA': 'Hawaiian', 'EV': 'ExpressJet',
        'MQ': 'Envoy Air', 'OO': 'SkyWest'
    }
    
    # Calculate performance metrics
    airline_performance = df.groupby('AIRLINE').agg({
        'ARRIVAL_DELAY': 'mean',
        'Delay_Status': lambda x: (x == 'On Time / Early').mean() * 100,
        'AIRLINE': 'count'
    }).round(2)
    
    airline_performance.columns = ['Avg_Delay', 'OnTime_Rate', 'Flight_Count']
    airline_performance['Airline_Name'] = [airline_names.get(code, code) for code in airline_performance.index]
    
    # Best and worst performers
    best_ontime = airline_performance.nlargest(3, 'OnTime_Rate')
    worst_delays = airline_performance.nlargest(3, 'Avg_Delay')
    
    col1, col2 = st.columns(2)
    
    with col1:
        st.success("🏆 **ON-TIME CHAMPIONS**")
        for i, (code, row) in enumerate(best_ontime.iterrows()):
            st.write(f"{i+1}. **{row['Airline_Name']}** - {row['OnTime_Rate']:.1f}% on-time")
    
    with col2:
        st.error("🚨 **DELAY LEADERS**")
        for i, (code, row) in enumerate(worst_delays.iterrows()):
            st.write(f"{i+1}. **{row['Airline_Name']}** - {row['Avg_Delay']:.1f} min avg delay")
    
    # Performance scatter plot
    st.subheader("📊 The Performance Matrix")
    
    fig = px.scatter(airline_performance, x='Avg_Delay', y='OnTime_Rate', 
                     size='Flight_Count', hover_name='Airline_Name',
                     title="Airline Performance: Delay vs On-Time Rate",
                     labels={'Avg_Delay': 'Average Delay (minutes)', 
                            'OnTime_Rate': 'On-Time Rate (%)',
                            'Flight_Count': 'Number of Flights'})
    
    # Add quadrant lines
    fig.add_hline(y=airline_performance['OnTime_Rate'].mean(), line_dash="dash", 
                  line_color="gray", annotation_text="Average On-Time Rate")
    fig.add_vline(x=airline_performance['Avg_Delay'].mean(), line_dash="dash", 
                  line_color="gray", annotation_text="Average Delay")
    
    st.plotly_chart(fig, use_container_width=True)
    
    st.markdown("""
    ### 🎯 Performance Insights:
    
    **The Sweet Spot:** Airlines in the top-right quadrant (high on-time rate, low delays) 
    represent the gold standard of performance.
    
    **Size vs Performance:** Larger airlines (bigger bubbles) face different challenges than 
    smaller carriers. Volume can impact consistency.
    
    **The Trade-offs:** Some airlines prioritize schedule adherence while others focus on 
    minimizing delay duration when delays do occur.
    """)

def story_temporal_insights(df):
    """Temporal patterns story"""
    st.markdown("""
    ## ⏰ Chapter 3: When Time Matters Most
    
    Timing is everything in aviation. Let's discover when flights are most likely to be delayed 
    and when passengers can expect smoother journeys.
    """)
    
    # Day of week analysis
    df['DAY_NAME'] = df['DATE'].dt.day_name()
    daily_performance = df.groupby('DAY_NAME').agg({
        'ARRIVAL_DELAY': 'mean',
        'Delay_Status': lambda x: (x == 'On Time / Early').mean() * 100
    }).reindex(['Monday', 'Tuesday', 'Wednesday', 'Thursday', 'Friday', 'Saturday', 'Sunday'])
    
    st.subheader("📅 The Weekly Rhythm")
    
    col1, col2 = st.columns(2)
    
    with col1:
        fig = px.bar(x=daily_performance.index, y=daily_performance['ARRIVAL_DELAY'],
                     title="Average Delay by Day of Week",
                     labels={'x': 'Day', 'y': 'Average Delay (minutes)'},
                     color=daily_performance['ARRIVAL_DELAY'], color_continuous_scale='reds')
        st.plotly_chart(fig, use_container_width=True)
    
    with col2:
        fig = px.line(x=daily_performance.index, y=daily_performance['Delay_Status'],
                      title="On-Time Rate by Day of Week", markers=True,
                      labels={'x': 'Day', 'y': 'On-Time Rate (%)'})
        st.plotly_chart(fig, use_container_width=True)
    
    # Find best and worst days
    best_day = daily_performance['Delay_Status'].idxmax()
    worst_day = daily_performance['Delay_Status'].idxmin()
    
    st.info(f"""
    **🎯 Travel Tip:** {best_day} is your best bet for on-time flights 
    ({daily_performance.loc[best_day, 'Delay_Status']:.1f}% on-time rate), 
    while {worst_day} tends to be more challenging 
    ({daily_performance.loc[worst_day, 'Delay_Status']:.1f}% on-time rate).
    """)
    
    # Hourly patterns
    st.subheader("🕐 The Daily Flight Rhythm")
    
    df['DEPARTURE_HOUR'] = (df['SCHEDULED_DEPARTURE'] // 100).astype(int)
    hourly_data = df.groupby('DEPARTURE_HOUR').agg({
        'ARRIVAL_DELAY': 'mean',
        'DEPARTURE_HOUR': 'count'
    })
    hourly_data.columns = ['Avg_Delay', 'Flight_Count']
    
    fig = make_subplots(specs=[[{"secondary_y": True}]])
    
    fig.add_trace(
        go.Bar(x=hourly_data.index, y=hourly_data['Flight_Count'], 
               name="Flight Volume", opacity=0.7),
        secondary_y=False,
    )
    
    fig.add_trace(
        go.Scatter(x=hourly_data.index, y=hourly_data['Avg_Delay'], 
                   name="Avg Delay", line=dict(color='red', width=3)),
        secondary_y=True,
    )
    
    fig.update_xaxes(title_text="Hour of Day")
    fig.update_yaxes(title_text="Number of Flights", secondary_y=False)
    fig.update_yaxes(title_text="Average Delay (minutes)", secondary_y=True)
    fig.update_layout(title_text="Flight Volume vs Delays Throughout the Day")
    
    st.plotly_chart(fig, use_container_width=True)
    
    # Peak insights
    peak_hour = hourly_data['Flight_Count'].idxmax()
    worst_delay_hour = hourly_data['Avg_Delay'].idxmax()
    
    st.markdown(f"""
    ### ⏰ Timing Insights:
    
    **Rush Hour:** {peak_hour}:00 is the busiest departure time with {hourly_data.loc[peak_hour, 'Flight_Count']} flights.
    
    **Delay Peak:** {worst_delay_hour}:00 has the highest average delays at {hourly_data.loc[worst_delay_hour, 'Avg_Delay']:.1f} minutes.
    
    **Early Bird Advantage:** Morning flights (6-9 AM) typically have better on-time performance 
    as delays haven't cascaded through the system yet.
    """)

def story_route_insights(df):
    """Route and geographic insights"""
    st.markdown("""
    ## 🗺️ Chapter 4: Routes & Geographic Patterns
    
    Every route tells a story. Some are smooth highways in the sky, while others are 
    notorious for delays. Let's map the aviation landscape.
    """)
    
    # Top routes analysis
    route_performance = df.groupby('Route').agg({
        'ARRIVAL_DELAY': 'mean',
        'Route': 'count',
        'DISTANCE': 'mean'
    }).round(2)
    route_performance.columns = ['Avg_Delay', 'Flight_Count', 'Avg_Distance']
    
    # Filter for routes with significant volume
    popular_routes = route_performance[route_performance['Flight_Count'] >= 10].copy()
    
    st.subheader("🛣️ The Busiest Sky Highways")
    
    top_routes = popular_routes.nlargest(10, 'Flight_Count')
    
    fig = px.bar(x=top_routes['Flight_Count'], y=top_routes.index, orientation='h',
                 title="Top 10 Routes by Flight Volume",
                 labels={'x': 'Number of Flights', 'y': 'Route'},
                 color=top_routes['Avg_Delay'], color_continuous_scale='RdYlGn_r')
    fig.update_layout(height=500, showlegend=False)
    st.plotly_chart(fig, use_container_width=True)
    
    # Route challenges
    st.subheader("🚨 The Most Challenging Routes")
    
    challenging_routes = popular_routes.nlargest(5, 'Avg_Delay')
    smooth_routes = popular_routes.nsmallest(5, 'Avg_Delay')
    
    col1, col2 = st.columns(2)
    
    with col1:
        st.error("**Most Delayed Routes**")
        for route, data in challenging_routes.iterrows():
            st.write(f"**{route}**: {data['Avg_Delay']:.1f} min avg delay")
    
    with col2:
        st.success("**Most Reliable Routes**")
        for route, data in smooth_routes.iterrows():
            st.write(f"**{route}**: {data['Avg_Delay']:.1f} min avg delay")
    
    # Distance vs delay analysis
    st.subheader("📏 Does Distance Matter?")
    
    # Sample for performance
    sample_df = df.sample(min(2000, len(df)))
    
    fig = px.scatter(sample_df, x='DISTANCE', y='ARRIVAL_DELAY', 
                     color='AIRLINE', opacity=0.6,
                     title="Flight Distance vs Arrival Delay",
                     labels={'DISTANCE': 'Distance (miles)', 
                            'ARRIVAL_DELAY': 'Arrival Delay (minutes)'})
    
    # Add trend line
    fig.add_scatter(x=sample_df['DISTANCE'], 
                   y=np.poly1d(np.polyfit(sample_df['DISTANCE'], sample_df['ARRIVAL_DELAY'], 1))(sample_df['DISTANCE']),
                   mode='lines', name='Trend', line=dict(color='red', dash='dash'))
    
    st.plotly_chart(fig, use_container_width=True)
    
    # Airport analysis
    st.subheader("🏢 Airport Performance Spotlight")
    
    airport_performance = df.groupby('ORIGIN_AIRPORT').agg({
        'ARRIVAL_DELAY': 'mean',
        'ORIGIN_AIRPORT': 'count'
    }).round(2)
    airport_performance.columns = ['Avg_Delay', 'Flight_Count']
    
    # Focus on major airports
    major_airports = airport_performance[airport_performance['Flight_Count'] >= 100]
    
    col1, col2 = st.columns(2)
    
    with col1:
        best_airports = major_airports.nsmallest(5, 'Avg_Delay')
        st.success("**Best Performing Major Airports**")
        for airport, data in best_airports.iterrows():
            st.write(f"**{airport}**: {data['Avg_Delay']:.1f} min avg delay")
    
    with col2:
        challenging_airports = major_airports.nlargest(5, 'Avg_Delay')
        st.error("**Most Challenging Major Airports**")
        for airport, data in challenging_airports.iterrows():
            st.write(f"**{airport}**: {data['Avg_Delay']:.1f} min avg delay")

def story_delay_insights(df):
    """Deep dive into delay patterns"""
    st.markdown("""
    ## 🚨 Chapter 5: The Delay Dilemma
    
    Delays are the nemesis of air travel. Let's dissect what causes them, 
    when they're most likely to occur, and their true impact on passengers.
    """)
    
    # Delay distribution
    st.subheader("📊 The Delay Spectrum")
    
    # Create delay categories
    def categorize_delay(delay):
        if delay <= 0:
            return "On Time/Early"
        elif delay <= 15:
            return "Minor (1-15 min)"
        elif delay <= 30:
            return "Moderate (16-30 min)"
        elif delay <= 60:
            return "Significant (31-60 min)"
        else:
            return "Major (60+ min)"
    
    df['Delay_Category'] = df['ARRIVAL_DELAY'].apply(categorize_delay)
    delay_dist = df['Delay_Category'].value_counts()
    
    fig = px.pie(values=delay_dist.values, names=delay_dist.index,
                 title="Distribution of Delay Severity")
    fig.update_traces(textposition='inside', textinfo='percent+label')
    st.plotly_chart(fig, use_container_width=True)
    
    # Delay impact analysis
    col1, col2, col3 = st.columns(3)
    
    with col1:
        minor_delays = (df['ARRIVAL_DELAY'] > 0) & (df['ARRIVAL_DELAY'] <= 15)
        st.metric("Minor Delays", f"{minor_delays.sum():,}", 
                 f"{minor_delays.mean()*100:.1f}% of flights")
    
    with col2:
        major_delays = df['ARRIVAL_DELAY'] > 60
        st.metric("Major Delays", f"{major_delays.sum():,}", 
                 f"{major_delays.mean()*100:.1f}% of flights")
    
    with col3:
        total_delay_hours = df[df['ARRIVAL_DELAY'] > 0]['ARRIVAL_DELAY'].sum() / 60
        st.metric("Total Delay Hours", f"{total_delay_hours:,.0f}", 
                 "Passenger time lost")
    
    # Delay causes (if available)
    delay_columns = ['AIR_SYSTEM_DELAY', 'SECURITY_DELAY', 'AIRLINE_DELAY', 
                    'LATE_AIRCRAFT_DELAY', 'WEATHER_DELAY']
    available_delay_cols = [col for col in delay_columns if col in df.columns and df[col].notna().any()]
    
    if available_delay_cols:
        st.subheader("🔍 What Causes Delays?")
        
        delay_causes = {}
        for col in available_delay_cols:
            cause_name = col.replace('_DELAY', '').replace('_', ' ').title()
            delay_causes[cause_name] = df[col].fillna(0).sum()
        
        if delay_causes:
            fig = px.bar(x=list(delay_causes.keys()), y=list(delay_causes.values()),
                         title="Total Delay Minutes by Cause",
                         labels={'x': 'Delay Cause', 'y': 'Total Delay Minutes'},
                         color=list(delay_causes.values()), color_continuous_scale='reds')
            st.plotly_chart(fig, use_container_width=True)
    
    # Delay cascading effect
    st.subheader("⛓️ The Cascading Effect")
    
    df['DEPARTURE_HOUR'] = (df['SCHEDULED_DEPARTURE'] // 100).astype(int)
    hourly_delays = df.groupby('DEPARTURE_HOUR')['ARRIVAL_DELAY'].mean()
    
    fig = px.line(x=hourly_delays.index, y=hourly_delays.values,
                  title="How Delays Build Throughout the Day", markers=True,
                  labels={'x': 'Departure Hour', 'y': 'Average Arrival Delay (minutes)'})
    fig.add_hline(y=0, line_dash="dash", line_color="green", annotation_text="On Time")
    st.plotly_chart(fig, use_container_width=True)
    
    st.markdown("""
    ### 🎯 Delay Insights:
    
    **The Morning Advantage:** Early flights start fresh with minimal delays, but as the day progresses, 
    delays compound like a snowball effect.
    
    **The Passenger Impact:** Even "minor" delays of 15 minutes can cause missed connections and 
    significant passenger frustration.
    
    **System-Wide Effects:** A single delayed aircraft can impact multiple subsequent flights, 
    creating a ripple effect throughout the network.
    """)

def story_conclusions(df):
    """Key takeaways and actionable insights"""
    st.markdown("""
    ## 🎯 Chapter 6: Key Takeaways & Actionable Insights
    
    After our deep dive into the data, what have we learned? Let's summarize the key findings 
    and their implications for different stakeholders.
    """)
    
    # Executive summary metrics
    col1, col2, col3, col4 = st.columns(4)
    
    with col1:
        st.metric("Data Reliability", "High", "97K+ flights analyzed")
    
    with col2:
        best_airline = df.groupby('AIRLINE')['Delay_Status'].apply(
            lambda x: (x == 'On Time / Early').mean()
        ).idxmax()
        st.metric("Top Performer", best_airline, "Highest on-time rate")
    
    with col3:
        peak_delay_hour = (df['SCHEDULED_DEPARTURE'] // 100).astype(int)
        peak_hour = df.groupby(peak_delay_hour)['ARRIVAL_DELAY'].mean().idxmax()
        st.metric("Avoid Hour", f"{peak_hour}:00", "Highest delays")
    
    with col4:
        improvement_potential = (100 - (df['Delay_Status'] == 'On Time / Early').mean() * 100)
        st.metric("Improvement Potential", f"{improvement_potential:.1f}%", "Flights could be optimized")
    
    # Stakeholder insights
    st.subheader("🎯 Insights by Stakeholder")
    
    stakeholder = st.selectbox("Select your perspective:", 
                              ["✈️ Airlines", "🏢 Airports", "👥 Passengers", "📊 Analysts"])
    
    if stakeholder == "✈️ Airlines":
        st.markdown("""
        ### For Airlines:
        
        **🏆 Performance Benchmarking:**
        - Top performers maintain 60%+ on-time rates
        - Focus on morning departure reliability
        - Route-specific optimization opportunities exist
        
        **💡 Operational Recommendations:**
        - Implement proactive delay management for afternoon flights
        - Invest in predictive analytics for weather and air traffic delays
        - Consider schedule padding for historically problematic routes
        
        **📈 Business Impact:**
        - 10% improvement in on-time performance could affect ~10,000 flights
        - Customer satisfaction directly correlates with punctuality
        - Operational efficiency gains compound throughout the day
        """)
    
    elif stakeholder == "🏢 Airports":
        st.markdown("""
        ### For Airports:
        
        **🚦 Traffic Management:**
        - Peak departure hours create bottlenecks
        - Ground operations efficiency varies significantly
        - Coordination between airlines affects overall performance
        
        **💡 Infrastructure Recommendations:**
        - Optimize gate allocation during peak hours
        - Implement better ground traffic management systems
        - Invest in weather resilience infrastructure
        
        **📊 Performance Metrics:**
        - Track airline-specific performance at your facility
        - Monitor delay propagation patterns
        - Benchmark against peer airports
        """)
    
    elif stakeholder == "👥 Passengers":
        st.markdown("""
        ### For Passengers:
        
        **🎯 Smart Travel Tips:**
        - Book morning flights for better on-time performance
        - Avoid peak travel hours when possible
        - Choose airlines with strong punctuality records
        
        **📱 Travel Strategy:**
        - Allow extra connection time for afternoon flights
        - Monitor weather patterns for your route
        - Consider alternative airports for better reliability
        
        **💰 Value Optimization:**
        - Factor delay probability into ticket pricing decisions
        - Understand your rights for significant delays
        - Use real-time data for travel decisions
        """)
    
    elif stakeholder == "📊 Analysts":
        st.markdown("""
        ### For Data Analysts:
        
        **🔍 Key Patterns Identified:**
        - Strong temporal correlation with delay patterns
        - Airline performance varies significantly (20+ percentage points)
        - Route-specific factors influence reliability
        
        **📈 Modeling Opportunities:**
        - Predictive models for delay probability
        - Network effect analysis for delay propagation
        - Weather impact quantification
        
        **🎯 Further Analysis:**
        - Seasonal variation analysis (expand dataset)
        - Economic impact assessment of delays
        - Machine learning for route optimization
        """)
    
    # Final recommendations
    st.subheader("🚀 Strategic Recommendations")
    
    st.success("""
    **Immediate Actions (0-3 months):**
    - Implement real-time delay monitoring dashboards
    - Focus improvement efforts on worst-performing routes
    - Enhance morning departure reliability processes
    """)
    
    st.info("""
    **Medium-term Initiatives (3-12 months):**
    - Develop predictive delay models using historical patterns
    - Optimize scheduling based on temporal insights
    - Implement cross-airline coordination protocols
    """)
    
    st.warning("""
    **Long-term Vision (1+ years):**
    - Industry-wide data sharing for system optimization
    - AI-powered dynamic scheduling systems
    - Infrastructure investments based on data insights
    """)
    
    st.markdown("""
    ---
    ### 🎉 Congratulations!
    
    You've completed the flight data story journey. These insights represent just the beginning 
    of what's possible with data-driven aviation analytics. The patterns we've uncovered can 
    drive real improvements in efficiency, customer satisfaction, and operational excellence.
    
    **Next Steps:** Use the other dashboard tabs to explore specific aspects in greater detail 
    and continue your data exploration journey!
    """)

def airline_analysis(df):
    """Airline performance analysis"""
    st.header("🏢 Airline Performance Analysis")
    
    col1, col2 = st.columns(2)
    
    with col1:
        # Average delay by airline
        airline_delays = df.groupby('AIRLINE')['ARRIVAL_DELAY'].mean().sort_values(ascending=True)
        
        fig = px.bar(
            x=airline_delays.values,
            y=airline_delays.index,
            orientation='h',
            title="Average Arrival Delay by Airline",
            labels={'x': 'Average Delay (minutes)', 'y': 'Airline'},
            color=airline_delays.values,
            color_continuous_scale='RdYlGn_r'
        )
        fig.update_layout(height=400, showlegend=False)
        st.plotly_chart(fig, use_container_width=True)
    
    with col2:
        # On-time performance by airline
        airline_ontime = df.groupby('AIRLINE')['Delay_Status'].apply(
            lambda x: (x == 'On Time / Early').mean() * 100
        ).sort_values(ascending=False)
        
        fig = px.bar(
            x=airline_ontime.index,
            y=airline_ontime.values,
            title="On-Time Performance by Airline",
            labels={'x': 'Airline', 'y': 'On-Time Rate (%)'},
            color=airline_ontime.values,
            color_continuous_scale='RdYlGn'
        )
        fig.update_layout(height=400, showlegend=False)
        st.plotly_chart(fig, use_container_width=True)
    
    # Flight volume by airline
    st.subheader("Flight Volume Distribution")
    airline_counts = df['AIRLINE'].value_counts()
    
    fig = px.pie(
        values=airline_counts.values,
        names=airline_counts.index,
        title="Market Share by Airline (Flight Volume)"
    )
    fig.update_traces(textposition='inside', textinfo='percent+label')
    fig.update_layout(height=500)
    st.plotly_chart(fig, use_container_width=True)

def temporal_analysis(df):
    """Temporal patterns analysis"""
    st.header("📅 Temporal Flight Patterns")
    
    col1, col2 = st.columns(2)
    
    with col1:
        # Monthly flight volume
        monthly_flights = df.groupby('MONTH_NAME').size().reindex([
            'January', 'February', 'March', 'April', 'May', 'June',
            'July', 'August', 'September', 'October', 'November', 'December'
        ])
        
        fig = px.line(
            x=monthly_flights.index,
            y=monthly_flights.values,
            title="Flight Volume by Month",
            labels={'x': 'Month', 'y': 'Number of Flights'},
            markers=True
        )
        fig.update_layout(height=400)
        st.plotly_chart(fig, use_container_width=True)
    
    with col2:
        # Daily pattern
        daily_pattern = df.groupby('DAY_NAME').size().reindex([
            'Monday', 'Tuesday', 'Wednesday', 'Thursday', 'Friday', 'Saturday', 'Sunday'
        ])
        
        fig = px.bar(
            x=daily_pattern.index,
            y=daily_pattern.values,
            title="Flight Volume by Day of Week",
            labels={'x': 'Day of Week', 'y': 'Number of Flights'},
            color=daily_pattern.values,
            color_continuous_scale='viridis'
        )
        fig.update_layout(height=400, showlegend=False)
        st.plotly_chart(fig, use_container_width=True)
    
    # Hourly departure pattern
    st.subheader("Departure Time Patterns")
    
    # Create hourly bins
    df['DEPARTURE_HOUR'] = (df['SCHEDULED_DEPARTURE'] // 100).astype(int)
    hourly_departures = df.groupby('DEPARTURE_HOUR').size()
    
    fig = px.area(
        x=hourly_departures.index,
        y=hourly_departures.values,
        title="Flight Departures by Hour of Day",
        labels={'x': 'Hour of Day', 'y': 'Number of Departures'}
    )
    fig.update_layout(height=400)
    st.plotly_chart(fig, use_container_width=True)
    
    # Heatmap of delays by day and hour
    st.subheader("Delay Patterns Heatmap")
    delay_heatmap = df.pivot_table(
        values='ARRIVAL_DELAY',
        index='DAY_NAME',
        columns='TIME_CATEGORY',
        aggfunc='mean'
    )
    
    fig = px.imshow(
        delay_heatmap.values,
        x=delay_heatmap.columns,
        y=delay_heatmap.index,
        title="Average Delay by Day and Time Period",
        color_continuous_scale='RdYlBu_r',
        aspect='auto'
    )
    fig.update_layout(height=400)
    st.plotly_chart(fig, use_container_width=True)

def route_analysis(df):
    """Route and geographic analysis"""
    st.header("🗺️ Route and Geographic Analysis")
    
    col1, col2 = st.columns(2)
    
    with col1:
        # Top routes by volume
        top_routes = df['Route'].value_counts().head(15)
        
        fig = px.bar(
            x=top_routes.values,
            y=top_routes.index,
            orientation='h',
            title="Top 15 Routes by Flight Volume",
            labels={'x': 'Number of Flights', 'y': 'Route'},
            color=top_routes.values,
            color_continuous_scale='viridis'
        )
        fig.update_layout(height=500, showlegend=False)
        st.plotly_chart(fig, use_container_width=True)
    
    with col2:
        # Distance vs delay scatter
        sample_df = df.sample(min(1000, len(df)))  # Sample for performance
        
        fig = px.scatter(
            sample_df,
            x='DISTANCE',
            y='ARRIVAL_DELAY',
            color='AIRLINE',
            title="Flight Distance vs Arrival Delay",
            labels={'DISTANCE': 'Distance (miles)', 'ARRIVAL_DELAY': 'Arrival Delay (minutes)'},
            opacity=0.6
        )
        fig.update_layout(height=500)
        st.plotly_chart(fig, use_container_width=True)
    
    # Top airports analysis
    st.subheader("Airport Analysis")
    
    col3, col4 = st.columns(2)
    
    with col3:
        # Busiest origin airports
        top_origins = df['ORIGIN_AIRPORT'].value_counts().head(10)
        
        fig = px.bar(
            x=top_origins.index,
            y=top_origins.values,
            title="Top 10 Busiest Origin Airports",
            labels={'x': 'Airport Code', 'y': 'Number of Departures'},
            color=top_origins.values,
            color_continuous_scale='blues'
        )
        fig.update_layout(height=400, showlegend=False)
        st.plotly_chart(fig, use_container_width=True)
    
    with col4:
        # Average delay by origin airport (top 10)
        origin_delays = df.groupby('ORIGIN_AIRPORT')['ARRIVAL_DELAY'].mean().sort_values(ascending=False).head(10)
        
        fig = px.bar(
            x=origin_delays.index,
            y=origin_delays.values,
            title="Top 10 Airports by Average Delay",
            labels={'x': 'Airport Code', 'y': 'Average Delay (minutes)'},
            color=origin_delays.values,
            color_continuous_scale='reds'
        )
        fig.update_layout(height=400, showlegend=False)
        st.plotly_chart(fig, use_container_width=True)

def delay_analysis(df):
    """Detailed delay analysis"""
    st.header("⏰ Delay Analysis Deep Dive")
    
    col1, col2 = st.columns(2)
    
    with col1:
        # Delay distribution
        fig = px.histogram(
            df,
            x='ARRIVAL_DELAY',
            nbins=50,
            title="Distribution of Arrival Delays",
            labels={'ARRIVAL_DELAY': 'Arrival Delay (minutes)', 'count': 'Frequency'}
        )
        fig.add_vline(x=0, line_dash="dash", line_color="red", annotation_text="On Time")
        fig.update_layout(height=400)
        st.plotly_chart(fig, use_container_width=True)
    
    with col2:
        # Delay status distribution
        delay_status_counts = df['Delay_Status'].value_counts()
        
        fig = px.pie(
            values=delay_status_counts.values,
            names=delay_status_counts.index,
            title="Flight Delay Status Distribution"
        )
        fig.update_traces(textposition='inside', textinfo='percent+label')
        fig.update_layout(height=400)
        st.plotly_chart(fig, use_container_width=True)
    
    # Delay causes analysis (if available)
    delay_columns = ['AIR_SYSTEM_DELAY', 'SECURITY_DELAY', 'AIRLINE_DELAY', 'LATE_AIRCRAFT_DELAY', 'WEATHER_DELAY']
    available_delay_cols = [col for col in delay_columns if col in df.columns and df[col].notna().any()]
    
    if available_delay_cols:
        st.subheader("Delay Causes Analysis")
        
        # Calculate average delay by cause
        delay_causes = {}
        for col in available_delay_cols:
            delay_causes[col.replace('_DELAY', '').replace('_', ' ').title()] = df[col].fillna(0).mean()
        
        if delay_causes:
            fig = px.bar(
                x=list(delay_causes.keys()),
                y=list(delay_causes.values()),
                title="Average Delay by Cause Type",
                labels={'x': 'Delay Cause', 'y': 'Average Delay (minutes)'},
                color=list(delay_causes.values()),
                color_continuous_scale='reds'
            )
            fig.update_layout(height=400, showlegend=False)
            st.plotly_chart(fig, use_container_width=True)
    
    # Delay vs scheduled time analysis
    st.subheader("Delay Patterns by Scheduled Departure Time")
    
    df['DEPARTURE_HOUR'] = (df['SCHEDULED_DEPARTURE'] // 100).astype(int)
    hourly_delays = df.groupby('DEPARTURE_HOUR')['ARRIVAL_DELAY'].mean()
    
    fig = px.line(
        x=hourly_delays.index,
        y=hourly_delays.values,
        title="Average Delay by Departure Hour",
        labels={'x': 'Departure Hour', 'y': 'Average Arrival Delay (minutes)'},
        markers=True
    )
    fig.add_hline(y=0, line_dash="dash", line_color="green", annotation_text="On Time")
    fig.update_layout(height=400)
    st.plotly_chart(fig, use_container_width=True)

def performance_metrics(df):
    """Advanced performance metrics and insights"""
    st.header("📈 Advanced Performance Metrics")
    
    # Performance summary table
    st.subheader("Airline Performance Summary")
    
    performance_summary = df.groupby('AIRLINE').agg({
        'ARRIVAL_DELAY': ['mean', 'std', 'count'],
        'CANCELLED': 'mean',
        'DISTANCE': 'mean'
    }).round(2)
    
    performance_summary.columns = ['Avg Delay', 'Delay Std', 'Flight Count', 'Cancel Rate', 'Avg Distance']
    performance_summary['On-Time Rate'] = df.groupby('AIRLINE')['Delay_Status'].apply(
        lambda x: (x == 'On Time / Early').mean() * 100
    ).round(1)
    
    st.dataframe(performance_summary.sort_values('Avg Delay'), use_container_width=True)
    
    col1, col2 = st.columns(2)
    
    with col1:
        # Correlation heatmap
        numeric_cols = ['DEPARTURE_DELAY', 'ARRIVAL_DELAY', 'DISTANCE', 'AIR_TIME', 'ELAPSED_TIME']
        available_numeric_cols = [col for col in numeric_cols if col in df.columns]
        
        if len(available_numeric_cols) > 1:
            corr_matrix = df[available_numeric_cols].corr()
            
            fig = px.imshow(
                corr_matrix.values,
                x=corr_matrix.columns,
                y=corr_matrix.index,
                title="Correlation Matrix of Flight Metrics",
                color_continuous_scale='RdBu',
                aspect='auto'
            )
            fig.update_layout(height=400)
            st.plotly_chart(fig, use_container_width=True)
    
    with col2:
        # Flight efficiency (actual vs scheduled time)
        if 'ELAPSED_TIME' in df.columns and 'SCHEDULED_TIME' in df.columns:
            df['TIME_EFFICIENCY'] = (df['SCHEDULED_TIME'] - df['ELAPSED_TIME']) / df['SCHEDULED_TIME'] * 100
            
            efficiency_by_airline = df.groupby('AIRLINE')['TIME_EFFICIENCY'].mean().sort_values(ascending=False)
            
            fig = px.bar(
                x=efficiency_by_airline.index,
                y=efficiency_by_airline.values,
                title="Flight Time Efficiency by Airline",
                labels={'x': 'Airline', 'y': 'Efficiency (%)'},
                color=efficiency_by_airline.values,
                color_continuous_scale='RdYlGn'
            )
            fig.update_layout(height=400, showlegend=False)
            st.plotly_chart(fig, use_container_width=True)
    
    # Monthly trends
    st.subheader("Monthly Performance Trends")
    
    monthly_metrics = df.groupby('MONTH_NAME').agg({
        'ARRIVAL_DELAY': 'mean',
        'CANCELLED': 'mean'
    }).reindex([
        'January', 'February', 'March', 'April', 'May', 'June',
        'July', 'August', 'September', 'October', 'November', 'December'
    ])
    
    fig = make_subplots(specs=[[{"secondary_y": True}]])
    
    fig.add_trace(
        go.Scatter(x=monthly_metrics.index, y=monthly_metrics['ARRIVAL_DELAY'], 
                  name="Avg Delay", line=dict(color='red')),
        secondary_y=False,
    )
    
    fig.add_trace(
        go.Scatter(x=monthly_metrics.index, y=monthly_metrics['CANCELLED'] * 100, 
                  name="Cancel Rate (%)", line=dict(color='blue')),
        secondary_y=True,
    )
    
    fig.update_xaxes(title_text="Month")
    fig.update_yaxes(title_text="Average Delay (minutes)", secondary_y=False)
    fig.update_yaxes(title_text="Cancellation Rate (%)", secondary_y=True)
    fig.update_layout(title_text="Monthly Delay and Cancellation Trends", height=400)
    
    st.plotly_chart(fig, use_container_width=True)

if __name__ == "__main__":
    main()