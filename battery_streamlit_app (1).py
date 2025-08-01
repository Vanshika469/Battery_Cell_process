import streamlit as st
import pandas as pd
import plotly.express as px
import plotly.graph_objects as go
from plotly.subplots import make_subplots
import random
import time
import numpy as np
from datetime import datetime, timedelta
import io
import json
from streamlit_option_menu import option_menu
import streamlit.components.v1 as components

# Page configuration with custom theme
st.set_page_config(
    page_title="🔋 Battery Analytics Hub",
    page_icon="🔋",
    layout="wide",
    initial_sidebar_state="expanded"
)

# Advanced CSS with animations and modern design
st.markdown("""
<style>
    @import url('https://fonts.googleapis.com/css2?family=Inter:wght@300;400;500;600;700&display=swap');
    
    .main {
        padding: 0rem 1rem;
    }
    
    .stApp {
        background: linear-gradient(135deg, #667eea 0%, #764ba2 100%);
        font-family: 'Inter', sans-serif;
    }
    
    .main-container {
        background: rgba(255, 255, 255, 0.95);
        backdrop-filter: blur(10px);
        border-radius: 20px;
        padding: 2rem;
        margin: 1rem 0;
        box-shadow: 0 20px 40px rgba(0,0,0,0.1);
        animation: slideUp 0.6s ease-out;
    }
    
    @keyframes slideUp {
        from { opacity: 0; transform: translateY(30px); }
        to { opacity: 1; transform: translateY(0); }
    }
    
    @keyframes pulse {
        0% { transform: scale(1); }
        50% { transform: scale(1.05); }
        100% { transform: scale(1); }
    }
    
    @keyframes glow {
        0%, 100% { box-shadow: 0 0 20px rgba(102, 126, 234, 0.3); }
        50% { box-shadow: 0 0 30px rgba(102, 126, 234, 0.6); }
    }
    
    .main-header {
        font-size: 3.5rem;
        font-weight: 700;
        background: linear-gradient(135deg, #667eea 0%, #764ba2 100%);
        -webkit-background-clip: text;
        -webkit-text-fill-color: transparent;
        text-align: center;
        margin-bottom: 2rem;
        text-shadow: 2px 2px 4px rgba(0,0,0,0.1);
        animation: pulse 2s infinite;
    }
    
    .section-header {
        font-size: 1.8rem;
        font-weight: 600;
        color: #2d3748;
        border-left: 4px solid #667eea;
        padding-left: 1rem;
        margin: 2rem 0 1rem 0;
        animation: slideUp 0.5s ease-out;
    }
    
    .metric-card {
        background: linear-gradient(135deg, #667eea 0%, #764ba2 100%);
        padding: 1.5rem;
        border-radius: 15px;
        color: white;
        margin: 0.5rem 0;
        box-shadow: 0 10px 25px rgba(102, 126, 234, 0.3);
        transition: all 0.3s ease;
        animation: glow 3s infinite;
    }
    
    .metric-card:hover {
        transform: translateY(-5px);
        box-shadow: 0 15px 35px rgba(102, 126, 234, 0.4);
    }
    
    .success-message {
        background: linear-gradient(135deg, #48bb78 0%, #38a169 100%);
        border: none;
        color: white;
        padding: 1rem 1.5rem;
        border-radius: 10px;
        margin: 1rem 0;
        box-shadow: 0 5px 15px rgba(72, 187, 120, 0.3);
        animation: slideUp 0.5s ease-out;
    }
    
    .error-message {
        background: linear-gradient(135deg, #f56565 0%, #e53e3e 100%);
        border: none;
        color: white;
        padding: 1rem 1.5rem;
        border-radius: 10px;
        margin: 1rem 0;
        box-shadow: 0 5px 15px rgba(245, 101, 101, 0.3);
        animation: slideUp 0.5s ease-out;
    }
    
    .info-card {
        background: linear-gradient(135deg, #4299e1 0%, #3182ce 100%);
        color: white;
        padding: 1.5rem;
        border-radius: 15px;
        margin: 1rem 0;
        box-shadow: 0 8px 20px rgba(66, 153, 225, 0.3);
        animation: slideUp 0.6s ease-out;
    }
    
    .stButton > button {
        background: linear-gradient(135deg, #667eea 0%, #764ba2 100%);
        color: white;
        border: none;
        border-radius: 10px;
        padding: 0.5rem 2rem;
        font-weight: 600;
        box-shadow: 0 5px 15px rgba(102, 126, 234, 0.3);
        transition: all 0.3s ease;
    }
    
    .stButton > button:hover {
        transform: translateY(-2px);
        box-shadow: 0 8px 25px rgba(102, 126, 234, 0.4);
    }
    
    .sidebar .sidebar-content {
        background: linear-gradient(180deg, #667eea 0%, #764ba2 100%);
        border-radius: 15px;
        margin: 1rem;
        padding: 1rem;
    }
    
    .nav-item {
        background: rgba(255, 255, 255, 0.1);
        margin: 0.5rem 0;
        padding: 0.8rem;
        border-radius: 10px;
        transition: all 0.3s ease;
    }
    
    .nav-item:hover {
        background: rgba(255, 255, 255, 0.2);
        transform: translateX(5px);
    }
    
    .chart-container {
        background: white;
        border-radius: 15px;
        padding: 1rem;
        box-shadow: 0 10px 25px rgba(0,0,0,0.1);
        margin: 1rem 0;
        animation: slideUp 0.7s ease-out;
    }
    
    .data-table {
        border-radius: 15px;
        overflow: hidden;
        box-shadow: 0 10px 25px rgba(0,0,0,0.1);
        animation: slideUp 0.8s ease-out;
    }
    
    .progress-container {
        background: white;
        border-radius: 15px;
        padding: 1.5rem;
        margin: 1rem 0;
        box-shadow: 0 8px 20px rgba(0,0,0,0.1);
        animation: slideUp 0.9s ease-out;
    }
    
    .footer {
        text-align: center;
        color: rgba(255, 255, 255, 0.8);
        padding: 2rem;
        margin-top: 3rem;
        border-top: 1px solid rgba(255, 255, 255, 0.2);
    }
    
    /* Custom scrollbar */
    ::-webkit-scrollbar {
        width: 8px;
    }
    
    ::-webkit-scrollbar-track {
        background: rgba(255, 255, 255, 0.1);
        border-radius: 10px;
    }
    
    ::-webkit-scrollbar-thumb {
        background: linear-gradient(135deg, #667eea 0%, #764ba2 100%);
        border-radius: 10px;
    }
    
    .stSelectbox > div > div {
        border-radius: 10px;
        border: 2px solid #e2e8f0;
        transition: all 0.3s ease;
    }
    
    .stSelectbox > div > div:focus-within {
        border-color: #667eea;
        box-shadow: 0 0 0 3px rgba(102, 126, 234, 0.1);
    }
    
    .stNumberInput > div > div > input {
        border-radius: 10px;
        border: 2px solid #e2e8f0;
        transition: all 0.3s ease;
    }
    
    .stNumberInput > div > div > input:focus {
        border-color: #667eea;
        box-shadow: 0 0 0 3px rgba(102, 126, 234, 0.1);
    }
</style>
""", unsafe_allow_html=True)

# Initialize session state with enhanced structure
def init_session_state():
    if 'cells_data' not in st.session_state:
        st.session_state.cells_data = {}
    if 'tasks_data' not in st.session_state:
        st.session_state.tasks_data = {}
    if 'simulation_running' not in st.session_state:
        st.session_state.simulation_running = False
    if 'historical_data' not in st.session_state:
        st.session_state.historical_data = []
    if 'current_page' not in st.session_state:
        st.session_state.current_page = "Setup Cells"
    if 'theme_color' not in st.session_state:
        st.session_state.theme_color = '#667eea'
    if 'animation_enabled' not in st.session_state:
        st.session_state.animation_enabled = True

init_session_state()

# Enhanced helper functions
def generate_cell_data(cell_type, cell_id):
    """Generate enhanced cell data with realistic parameters"""
    base_voltage = 3.2 if cell_type == "lfp" else 3.6
    voltage_variation = random.uniform(-0.1, 0.1)
    voltage = round(base_voltage + voltage_variation, 2)
    
    min_voltage = 2.8 if cell_type == "lfp" else 3.2
    max_voltage = 3.6 if cell_type == "lfp" else 4.0
    current = round(random.uniform(-2, 5), 2)
    temp = round(random.uniform(25, 40), 1)
    capacity = round(abs(voltage * current) if current != 0 else random.uniform(10, 50), 2)
    
    return {
        "cell_id": cell_id,
        "voltage": voltage,
        "current": current,
        "temp": temp,
        "capacity": capacity,
        "min_voltage": min_voltage,
        "max_voltage": max_voltage,
        "cell_type": cell_type,
        "status": "Active",
        "health": round(random.uniform(85, 100), 1),
        "cycle_count": random.randint(50, 500),
        "last_updated": datetime.now().strftime("%H:%M:%S")
    }

def create_animated_metric_card(label, value, delta=None, help_text=None):
    """Create animated metric cards"""
    delta_html = f"<div style='font-size: 0.8rem; opacity: 0.8;'>{delta}</div>" if delta else ""
    help_html = f"<div style='font-size: 0.7rem; opacity: 0.6; margin-top: 0.5rem;'>{help_text}</div>" if help_text else ""
    
    st.markdown(f"""
    <div class="metric-card">
        <div style="font-size: 0.9rem; opacity: 0.9; margin-bottom: 0.5rem;">{label}</div>
        <div style="font-size: 2rem; font-weight: 700;">{value}</div>
        {delta_html}
        {help_html}
    </div>
    """, unsafe_allow_html=True)

def simulate_real_time_data():
    """Enhanced real-time simulation with more realistic behavior"""
    current_time = datetime.now()
    
    for cell_key, cell_data in st.session_state.cells_data.items():
        # Simulate realistic battery behavior
        base_temp = 30
        temp_drift = np.sin(time.time() * 0.1) * 5
        cell_data['temp'] = round(base_temp + temp_drift + random.uniform(-2, 2), 1)
        
        # Voltage simulation with charge/discharge cycles
        time_factor = time.time() * 0.05
        if cell_data['cell_type'] == 'lfp':
            cell_data['voltage'] = round(3.2 + 0.3 * np.sin(time_factor) + random.uniform(-0.02, 0.02), 2)
        else:
            cell_data['voltage'] = round(3.6 + 0.3 * np.sin(time_factor) + random.uniform(-0.02, 0.02), 2)
        
        # Current simulation
        cell_data['current'] = round(2 * np.cos(time_factor * 1.5) + random.uniform(-0.5, 0.5), 2)
        
        # Capacity calculation
        cell_data['capacity'] = round(abs(cell_data['voltage'] * cell_data['current']), 2)
        
        # Health degradation simulation
        if random.random() < 0.1:  # 10% chance of slight health decrease
            cell_data['health'] = max(80, cell_data['health'] - random.uniform(0, 0.1))
        
        cell_data['last_updated'] = current_time.strftime("%H:%M:%S")
        
        # Keep values within bounds
        cell_data['voltage'] = max(cell_data['min_voltage'], 
                                 min(cell_data['max_voltage'], cell_data['voltage']))
        cell_data['temp'] = max(15, min(60, cell_data['temp']))

def create_advanced_charts():
    """Create advanced, animated charts"""
    if not st.session_state.cells_data:
        return
    
    df = pd.DataFrame.from_dict(st.session_state.cells_data, orient='index')
    
    # Enhanced voltage chart with animations
    fig_voltage = go.Figure()
    
    for cell_type in df['cell_type'].unique():
        cell_data = df[df['cell_type'] == cell_type]
        fig_voltage.add_trace(go.Bar(
            x=cell_data.index,
            y=cell_data['voltage'],
            name=f'{cell_type.upper()} Cells',
            marker=dict(
                color='#ff7f0e' if cell_type == 'lfp' else '#1f77b4',
                line=dict(width=2, color='white')
            ),
            hovertemplate='<b>%{x}</b><br>Voltage: %{y:.2f}V<br>Type: ' + cell_type + '<extra></extra>'
        ))
    
    fig_voltage.update_layout(
        title=dict(text="🔋 Cell Voltage Distribution", font=dict(size=20, color='#2d3748')),
        xaxis_title="Cell ID",
        yaxis_title="Voltage (V)",
        plot_bgcolor='rgba(0,0,0,0)',
        paper_bgcolor='rgba(0,0,0,0)',
        height=400,
        showlegend=True,
        hovermode='x unified'
    )
    
    return fig_voltage

def create_task_progress_visualization():
    """Create animated task progress visualization"""
    if not st.session_state.tasks_data:
        return None
    
    tasks_df = pd.DataFrame.from_dict(st.session_state.tasks_data, orient='index')
    
    fig = go.Figure()
    
    colors = {'CC_CV': '#667eea', 'IDLE': '#48bb78', 'CC_CD': '#f56565'}
    
    for i, (task_id, task) in enumerate(st.session_state.tasks_data.items()):
        color = colors.get(task['task_type'], '#4a5568')
        progress = task.get('progress', 0)
        
        fig.add_trace(go.Bar(
            x=[progress],
            y=[task_id],
            orientation='h',
            name=task['task_type'],
            marker=dict(color=color),
            text=f"{progress}%",
            textposition='inside',
            hovertemplate=f"<b>{task_id}</b><br>Type: {task['task_type']}<br>Progress: {progress}%<extra></extra>"
        ))
    
    fig.update_layout(
        title="⚡ Task Progress Overview",
        xaxis_title="Progress (%)",
        yaxis_title="Tasks",
        height=max(300, len(st.session_state.tasks_data) * 60),
        showlegend=False,
        plot_bgcolor='rgba(0,0,0,0)',
        paper_bgcolor='rgba(0,0,0,0)'
    )
    
    return fig

# Enhanced navigation with icons
def create_navigation():
    selected = option_menu(
        menu_title=None,
        options=["🏠 Setup Cells", "⚡ Add Tasks", "📊 Dashboard", "💾 Export"],
        icons=['house', 'lightning', 'graph-up', 'download'],
        menu_icon="cast",
        default_index=0,
        orientation="horizontal",
        styles={
            "container": {"padding": "0!important", "background-color": "transparent"},
            "icon": {"color": "#667eea", "font-size": "18px"},
            "nav-link": {
                "font-size": "16px",
                "text-align": "center",
                "margin": "0px",
                "padding": "10px",
                "border-radius": "10px",
                "background-color": "rgba(255,255,255,0.1)",
                "color": "white"
            },
            "nav-link-selected": {"background-color": "#667eea"},
        }
    )
    return selected

# Main application
def main():
    st.markdown('<div class="main-container">', unsafe_allow_html=True)
    
    # Header with animation
    st.markdown('<h1 class="main-header">🔋 Battery Analytics Hub</h1>', unsafe_allow_html=True)
    
    # Navigation
    selected_page = create_navigation()
    
    # Page routing
    if "Setup Cells" in selected_page:
        setup_cells_page()
    elif "Add Tasks" in selected_page:
        add_tasks_page()
    elif "Dashboard" in selected_page:
        dashboard_page()
    elif "Export" in selected_page:
        export_page()
    
    st.markdown('</div>', unsafe_allow_html=True)
    
    # Footer
    st.markdown("""
    <div class="footer">
        <p>🔋 Battery Analytics Hub v2.0 | Built with ❤️ using Streamlit | 
        <a href="#" style="color: rgba(255,255,255,0.8);">Documentation</a> | 
        <a href="#" style="color: rgba(255,255,255,0.8);">Support</a></p>
    </div>
    """, unsafe_allow_html=True)

def setup_cells_page():
    st.markdown('<h2 class="section-header">🏠 Battery Cell Configuration</h2>', unsafe_allow_html=True)
    
    col1, col2 = st.columns([1, 2])
    
    with col1:
        st.markdown('<div class="info-card">', unsafe_allow_html=True)
        st.markdown("### ➕ Add New Cells")
        
        with st.form("enhanced_cell_form", clear_on_submit=True):
            num_cells = st.number_input("Number of cells", min_value=1, max_value=50, value=1, help="Enter the number of battery cells to add")
            
            st.markdown("**Cell Configuration:**")
            cell_configs = []
            
            for i in range(int(num_cells)):
                col_a, col_b = st.columns(2)
                with col_a:
                    cell_type = st.selectbox(f"Cell {i+1} Type", ["lfp", "nmc"], key=f"type_{i}", 
                                           help=f"LFP: Lithium Iron Phosphate, NMC: Nickel Manganese Cobalt")
                with col_b:
                    custom_id = st.text_input(f"Custom ID", value=f"CELL_{i+1:03d}", key=f"id_{i}")
                
                cell_configs.append((cell_type, custom_id))
            
            submitted = st.form_submit_button("🚀 Add Cells", type="primary", use_container_width=True)
            
            if submitted:
                for cell_type, custom_id in cell_configs:
                    cell_key = f"{custom_id}_{cell_type}"
                    if cell_key not in st.session_state.cells_data:
                        st.session_state.cells_data[cell_key] = generate_cell_data(cell_type, custom_id)
                
                st.markdown('<div class="success-message">✅ Cells added successfully with enhanced monitoring!</div>', 
                          unsafe_allow_html=True)
                time.sleep(1)
                st.rerun()
        
        st.markdown('</div>', unsafe_allow_html=True)
    
    with col2:
        st.markdown('<div class="chart-container">', unsafe_allow_html=True)
        st.markdown("### 📊 Current Cell Overview")
        
        if st.session_state.cells_data:
            # Enhanced data table with styling
            df_cells = pd.DataFrame.from_dict(st.session_state.cells_data, orient='index')
            
            # Interactive data editor with enhanced styling
            edited_df = st.data_editor(
                df_cells,
                use_container_width=True,
                hide_index=False,
                height=400,
                column_config={
                    "voltage": st.column_config.NumberColumn("⚡ Voltage (V)", format="%.2f", min_value=0, max_value=5),
                    "current": st.column_config.NumberColumn("🔌 Current (A)", format="%.2f"),
                    "temp": st.column_config.NumberColumn("🌡️ Temperature (°C)", format="%.1f", min_value=0, max_value=100),
                    "capacity": st.column_config.NumberColumn("🔋 Capacity (Wh)", format="%.2f", min_value=0),
                    "health": st.column_config.ProgressColumn("💚 Health (%)", min_value=0, max_value=100, format="%.1f"),
                    "cycle_count": st.column_config.NumberColumn("🔄 Cycles", format="%d"),
                    "cell_type": st.column_config.SelectboxColumn("🏷️ Type", options=["lfp", "nmc"]),
                    "status": st.column_config.SelectboxColumn("📊 Status", options=["Active", "Inactive", "Maintenance"])
                }
            )
            
            # Update session state
            st.session_state.cells_data = edited_df.to_dict('index')
            
            # Quick actions
            st.markdown("### ⚡ Quick Actions")
            col_x, col_y, col_z = st.columns(3)
            
            with col_x:
                if st.button("🔄 Refresh Data", use_container_width=True):
                    simulate_real_time_data()
                    st.rerun()
            
            with col_y:
                cells_to_remove = st.multiselect("🗑️ Remove Cells", list(st.session_state.cells_data.keys()))
                
            with col_z:
                if st.button("❌ Remove Selected", use_container_width=True, disabled=not cells_to_remove):
                    for cell_key in cells_to_remove:
                        del st.session_state.cells_data[cell_key]
                    st.success(f"Removed {len(cells_to_remove)} cells")
                    st.rerun()
        else:
            st.markdown('<div class="info-card">🔋 No cells configured yet. Add some cells to get started with your battery analysis!</div>', 
                       unsafe_allow_html=True)
        
        st.markdown('</div>', unsafe_allow_html=True)
    
    # Enhanced metrics display
    if st.session_state.cells_data:
        st.markdown('<h3 class="section-header">📈 Live Metrics Dashboard</h3>', unsafe_allow_html=True)
        
        df = pd.DataFrame.from_dict(st.session_state.cells_data, orient='index')
        
        col1, col2, col3, col4, col5 = st.columns(5)
        
        with col1:
            create_animated_metric_card("Total Cells", len(st.session_state.cells_data), 
                                      help_text="Active battery cells in system")
        
        with col2:
            avg_voltage = df['voltage'].mean()
            create_animated_metric_card("Avg Voltage", f"{avg_voltage:.2f}V", 
                                      delta=f"±{df['voltage'].std():.2f}V std", 
                                      help_text="Mean voltage across all cells")
        
        with col3:
            avg_temp = df['temp'].mean()
            temp_status = "🟢 Normal" if avg_temp < 40 else "🟡 Warm" if avg_temp < 50 else "🔴 Hot"
            create_animated_metric_card("Avg Temperature", f"{avg_temp:.1f}°C", 
                                      delta=temp_status, 
                                      help_text="Average operating temperature")
        
        with col4:
            total_capacity = df['capacity'].sum()
            create_animated_metric_card("Total Capacity", f"{total_capacity:.1f}Wh", 
                                      help_text="Combined capacity of all cells")
        
        with col5:
            avg_health = df['health'].mean()
            health_status = "🟢 Excellent" if avg_health > 95 else "🟡 Good" if avg_health > 85 else "🔴 Degraded"
            create_animated_metric_card("Avg Health", f"{avg_health:.1f}%", 
                                      delta=health_status, 
                                      help_text="Overall battery health")

def add_tasks_page():
    st.markdown('<h2 class="section-header">⚡ Task Management Center</h2>', unsafe_allow_html=True)
    
    col1, col2 = st.columns([1, 2])
    
    with col1:
        st.markdown('<div class="info-card">', unsafe_allow_html=True)
        st.markdown("### ➕ Create New Task")
        
        with st.form("enhanced_task_form", clear_on_submit=True):
            task_name = st.text_input("Task Name", value=f"Task_{len(st.session_state.tasks_data)+1:03d}")
            task_type = st.selectbox("Task Type", ["CC_CV", "IDLE", "CC_CD"], 
                                   help="Constant Current-Constant Voltage, Idle, or Constant Current-Constant Discharge")
            
            task_params = {"task_name": task_name}
            
            if task_type == "CC_CV":
                st.markdown("**🔋 CC_CV Parameters:**")
                col_a, col_b = st.columns(2)
                with col_a:
                    cc_value = st.number_input("CC Value", value=5.0, min_value=0.1, step=0.1)
                    cc_unit = st.selectbox("Unit", ["A", "W"])
                    task_params['cc_cp'] = f"{cc_value}{cc_unit}"
                    task_params['cv_voltage'] = st.number_input("CV Voltage (V)", value=4.0, min_value=0.1, step=0.1)
                
                with col_b:
                    task_params['current'] = st.number_input("Current (A)", value=2.0, min_value=0.1, step=0.1)
                    task_params['capacity'] = st.number_input("Capacity", value=10.0, min_value=0.1, step=0.1)
                
                task_params['time_seconds'] = st.number_input("Duration (seconds)", value=3600, min_value=1, step=60)
                
            elif task_type == "IDLE":
                st.markdown("**⏱️ IDLE Parameters:**")
                task_params['time_seconds'] = st.number_input("Duration (seconds)", value=1800, min_value=1, step=60)
                
            elif task_type == "CC_CD":
                st.markdown("**🔌 CC_CD Parameters:**")
                col_a, col_b = st.columns(2)
                with col_a:
                    cc_value = st.number_input("CC Value", value=5.0, min_value=0.1, step=0.1)
                    cc_unit = st.selectbox("Unit", ["A", "W"])
                    task_params['cc_cp'] = f"{cc_value}{cc_unit}"
                    task_params['voltage'] = st.number_input("Voltage (V)", value=3.2, min_value=0.1, step=0.1)
                
                with col_b:
                    task_params['capacity'] = st.number_input("Capacity", value=10.0, min_value=0.1, step=0.1)
                    task_params['time_seconds'] = st.number_input("Duration (seconds)", value=3600, min_value=1, step=60)
            
            priority = st.selectbox("Priority", ["Low", "Medium", "High", "Critical"])
            
            submitted = st.form_submit_button("🚀 Create Task", type="primary", use_container_width=True)
            
            if submitted:
                task_key = f"task_{len(st.session_state.tasks_data)+1:03d}"
                
                task_data = {
                    "task_type": task_type,
                    "priority": priority,
                    "status": "Pending",
                    "