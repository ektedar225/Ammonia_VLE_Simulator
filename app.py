import streamlit as st
import numpy as np
import matplotlib.pyplot as plt
import seaborn as sns
from src.solver import perform_flash_calculation
from src.transport import simulate_2d_diffusion

# --- Page Config ---
st.set_page_config(page_title="Ammonia-Water Process Simulator", layout="wide")

# Custom CSS for better styling
st.markdown("""
    <style>
        .main-header {
            background: linear-gradient(135deg, #667eea 0%, #764ba2 100%);
            padding: 30px;
            border-radius: 10px;
            color: white;
            text-align: center;
        }
        .main-header h1 {
            font-size: 2.5em;
            margin: 0;
            font-weight: bold;
        }
        .main-header p {
            font-size: 1.1em;
            margin: 10px 0 0 0;
        }
        .card {
            background: white;
            border-radius: 10px;
            padding: 20px;
            box-shadow: 0 2px 8px rgba(0,0,0,0.1);
            border-left: 4px solid #667eea;
            color: #1f1f1f;
        }
        .card h3, .card h4, .card h5 {
            color: #667eea;
            margin-top: 0;
        }
        .card p {
            color: #1f1f1f;
        }
        .card ul {
            color: #1f1f1f;
        }
        .metric-box {
            background: linear-gradient(135deg, #667eea 0%, #764ba2 100%);
            color: white;
            padding: 20px;
            border-radius: 10px;
            text-align: center;
            font-weight: bold;
        }
        .footer {
            background: linear-gradient(135deg, #667eea 0%, #764ba2 100%);
            color: white;
            padding: 25px;
            text-align: center;
            border-radius: 10px;
            margin-top: 50px;
            font-size: 0.9em;
            border-top: 3px solid #667eea;
        }
        .footer p {
            margin: 5px 0;
            color: white;
        }
    </style>
""", unsafe_allow_html=True)

st.markdown("""
    <div class="main-header">
        <h1>Ammonia-Water Process Simulator</h1>
        <p>Advanced Thermodynamics, Phase Equilibrium & Spatial Analysis</p>
    </div>
""", unsafe_allow_html=True)

st.markdown("""
This comprehensive application simulates:
- **Vapor-Liquid Equilibrium** using thermodynamic models
- **Dynamic Evaporation** processes and tank depletion
- **Diffusion & CFD** simulations for gas transport
- **System Performance** analysis and optimization
""", unsafe_allow_html=True)

# --- Navigation Menu ---
st.markdown("---")
navigation = st.selectbox(
    "Select Module:",
    ["Home", "VLE & Phase Change", "Batch Evaporation", "Diffusion CFD", "Theory & Documentation", "Performance Analysis"]
)

# =========================================
# HOME PAGE
# =========================================
if navigation == "Home":
    # Hero Video Section
    st.markdown("""
    <style>
        .hero-video-container {
            position: relative;
            width: 100%;
            height: 500px;
            overflow: hidden;
            border-radius: 10px;
            box-shadow: 0 4px 15px rgba(0,0,0,0.2);
        }
        .hero-video-container video {
            width: 100%;
            height: 100%;
            object-fit: cover;
        }
        .hero-overlay {
            position: absolute;
            top: 0;
            left: 0;
            width: 100%;
            height: 100%;
            background: linear-gradient(135deg, rgba(102, 126, 234, 0.4), rgba(118, 75, 162, 0.4));
            display: flex;
            align-items: center;
            justify-content: center;
            z-index: 2;
        }
        .hero-text {
            text-align: center;
            color: white;
            z-index: 3;
        }
        .hero-text h2 {
            font-size: 3em;
            font-weight: bold;
            margin: 0;
            text-shadow: 2px 2px 4px rgba(0,0,0,0.5);
        }
        .hero-text p {
            font-size: 1.3em;
            margin: 10px 0 0 0;
            text-shadow: 1px 1px 3px rgba(0,0,0,0.5);
        }
    </style>
    <div class="hero-video-container">
        <video autoplay muted loop>
            <source src="https://www.pexels.com/download/video/8490212/" type="video/mp4">
        </video>
        <div class="hero-overlay">
            <div class="hero-text">
                <h2>Ammonia-Water Process Simulator</h2>
                <p>Advanced Thermodynamics & Analysis Platform</p>
            </div>
        </div>
    </div>
    """, unsafe_allow_html=True)
    
    st.markdown("---")
    st.markdown("<h2 style='color: #667eea;'>Explore Our Capabilities</h2>", unsafe_allow_html=True)
    
    col1, col2 = st.columns(2)
    
    with col1:
        st.markdown("""
        <div class="card">
            <h3>Getting Started</h3>
            <p>Navigate through different modules using the selector above:</p>
            <ul>
                <li><strong>VLE & Phase Change:</strong> Calculate equilibrium states</li>
                <li><strong>Batch Evaporation:</strong> Time-dependent simulations</li>
                <li><strong>Diffusion CFD:</strong> Spatial gas transport</li>
                <li><strong>Theory:</strong> Scientific background</li>
                <li><strong>Performance:</strong> System analysis tools</li>
            </ul>
        </div>
        """, unsafe_allow_html=True)
    
    with col2:
        st.markdown("""
        <div class="card">
            <h3>Key Features</h3>
            <ul>
                <li>Real-time calculations</li>
                <li>Interactive visualizations</li>
                <li>Multi-physics simulation</li>
                <li>Professional-grade outputs</li>
                <li>Comprehensive documentation</li>
            </ul>
        </div>
        """, unsafe_allow_html=True)

# =========================================
# VLE CALCULATION PAGE
# =========================================
elif navigation == "VLE & Phase Change":
    st.markdown("<h2 style='color: #667eea;'>Vapor-Liquid Equilibrium Analysis</h2>", unsafe_allow_html=True)
    st.markdown("Calculate equilibrium compositions and phase states for ammonia-water mixtures.")
    
    col1, col2 = st.columns([1, 2])
    
    with col1:
        st.markdown("<div class='card'><h4>Input Parameters</h4></div>", unsafe_allow_html=True)
        T_c = st.slider("Temperature (°C)", 0.0, 150.0, 25.0)
        P_bar = st.number_input("Pressure (Bar)", 0.1, 50.0, 1.0)
        z_nh3 = st.slider("Feed NH3 Mole Fraction", 0.0, 1.0, 0.5, 0.01)
        
        calculate_btn = st.button("Calculate Equilibrium", key="vle_calc", use_container_width=True)
        
        if calculate_btn:
            T_k = T_c + 273.15
            res = perform_flash_calculation(T_k, P_bar, z_nh3)
            st.session_state.vle_result = res

    with col2:
        st.markdown("<h4>Results & Analysis</h4>", unsafe_allow_html=True)
        
        if 'vle_result' in st.session_state:
            res = st.session_state.vle_result
            
            col_metrics = st.columns(3)
            with col_metrics[0]:
                st.markdown(f"""
                <div class="metric-box">
                    <div>State</div>
                    <div style='font-size: 1.3em;'>{res.get('status', 'Unknown')}</div>
                </div>
                """, unsafe_allow_html=True)
            
            with col_metrics[1]:
                st.markdown(f"""
                <div class="metric-box">
                    <div>Vapor Fraction</div>
                    <div style='font-size: 1.3em;'>{res.get('vapor_fraction', 0)*100:.2f}%</div>
                </div>
                """, unsafe_allow_html=True)
            
            with col_metrics[2]:
                st.markdown(f"""
                <div class="metric-box">
                    <div>Temperature</div>
                    <div style='font-size: 1.3em;'>{T_c:.1f} °C</div>
                </div>
                """, unsafe_allow_html=True)
            
            st.markdown("---")
            
            col_comp1, col_comp2 = st.columns(2)
            
            with col_comp1:
                st.markdown("""
                <div class="card">
                    <h5>Liquid Phase Composition</h5>
                </div>
                """, unsafe_allow_html=True)
                st.metric("NH3 Mole Fraction", f"{res.get('x_nh3', 0):.4f}")
                st.metric("H2O Mole Fraction", f"{1 - res.get('x_nh3', 0):.4f}")
            
            with col_comp2:
                st.markdown("""
                <div class="card">
                    <h5>Vapor Phase Composition</h5>
                </div>
                """, unsafe_allow_html=True)
                st.metric("NH3 Mole Fraction", f"{res.get('y_nh3', 0):.4f}")
                st.metric("H2O Mole Fraction", f"{1 - res.get('y_nh3', 0):.4f}")
            
            # Visualization
            st.markdown("---")
            st.markdown("<h4>Phase Distribution</h4>", unsafe_allow_html=True)
            
            fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(12, 4))
            
            # Pie chart
            phases = ['Liquid (H2O)', 'Liquid (NH3)', 'Vapor (H2O)', 'Vapor (NH3)']
            L = 1 - res['vapor_fraction']
            V = res['vapor_fraction']
            liq_nh3 = L * res.get('x_nh3', 0)
            liq_h2o = L * (1 - res.get('x_nh3', 0))
            vap_nh3 = V * res.get('y_nh3', 0)
            vap_h2o = V * (1 - res.get('y_nh3', 0))
            values = [liq_h2o, liq_nh3, vap_h2o, vap_nh3]
            colors = ['#667eea', '#a29bfe', '#fd79a8', '#fdcb6e']
            
            ax1.pie(values, labels=phases, autopct='%1.1f%%', colors=colors, startangle=90)
            ax1.set_title("Component Distribution")
            
            # Bar chart
            comp_data = {
                'Liquid': res.get('x_nh3', 0),
                'Vapor': res.get('y_nh3', 0)
            }
            ax2.bar(comp_data.keys(), comp_data.values(), color=['#667eea', '#fd79a8'], width=0.6)
            ax2.set_ylabel('NH3 Mole Fraction')
            ax2.set_title('NH3 Selectivity')
            ax2.set_ylim([0, 1])
            ax2.grid(axis='y', alpha=0.3)
            
            plt.tight_layout()
            st.pyplot(fig)
        else:
            st.info("Click 'Calculate Equilibrium' to see results and visualizations.")

# =========================================
# BATCH EVAPORATION PAGE
# =========================================
elif navigation == "Batch Evaporation":
    st.markdown("<h2 style='color: #667eea;'>Time-Dependent Tank Evaporation</h2>", unsafe_allow_html=True)
    st.markdown("Simulate how an open tank of Ammonia loses mass over time due to evaporation.")
    
    c1, c2 = st.columns(2)
    with c1:
        st.markdown("<div class='card'><h4>Simulation Parameters</h4></div>", unsafe_allow_html=True)
        initial_mass = st.number_input("Initial Mass (kg)", 10.0, 1000.0, 100.0)
        evap_rate_const = st.slider("Evaporation Rate Constant (k)", 0.01, 0.5, 0.05)
        sim_time = st.slider("Simulation Time (hours)", 1, 48, 10)
        
        run_evap = st.button("Run Simulation", use_container_width=True)
    
    with c2:
        if run_evap or True:
            t = np.linspace(0, sim_time, 100)
            mass_profile = initial_mass * np.exp(-evap_rate_const * t)
            
            fig, ax = plt.subplots(figsize=(8, 5))
            ax.plot(t, mass_profile, color='#667eea', linewidth=3, label='Mass Profile')
            ax.fill_between(t, mass_profile, color='#667eea', alpha=0.2)
            
            # Add annotations
            ax.axhline(y=initial_mass/2, color='red', linestyle='--', alpha=0.5, label='50% Remaining')
            half_life = np.log(2) / evap_rate_const
            if half_life <= sim_time:
                ax.axvline(x=half_life, color='red', linestyle='--', alpha=0.5)
            
            ax.set_xlabel("Time (Hours)", fontsize=11, fontweight='bold')
            ax.set_ylabel("Mass Remaining (kg)", fontsize=11, fontweight='bold')
            ax.set_title("Tank Depletion Profile", fontsize=13, fontweight='bold')
            ax.grid(True, linestyle="--", alpha=0.3)
            ax.legend()
            
            st.pyplot(fig)
    
    # Summary statistics
    st.markdown("---")
    col_stat1, col_stat2, col_stat3 = st.columns(3)
    
    with col_stat1:
        final_mass = initial_mass * np.exp(-evap_rate_const * sim_time)
        st.markdown(f"""
        <div class="metric-box">
            <div>Final Mass</div>
            <div style='font-size: 1.3em;'>{final_mass:.2f} kg</div>
        </div>
        """, unsafe_allow_html=True)
    
    with col_stat2:
        mass_lost = initial_mass - final_mass
        st.markdown(f"""
        <div class="metric-box">
            <div>Mass Lost</div>
            <div style='font-size: 1.3em;'>{mass_lost:.2f} kg</div>
        </div>
        """, unsafe_allow_html=True)
    
    with col_stat3:
        percent_lost = (mass_lost / initial_mass) * 100
        st.markdown(f"""
        <div class="metric-box">
            <div>Percentage Lost</div>
            <div style='font-size: 1.3em;'>{percent_lost:.2f}%</div>
        </div>
        """, unsafe_allow_html=True)

# =========================================
# DIFFUSION CFD PAGE
# =========================================
elif navigation == "Diffusion CFD":
    st.markdown("<h2 style='color: #667eea;'>2D CFD Simulation: Ammonia Diffusion</h2>", unsafe_allow_html=True)
    st.markdown("Numerical solution of Fick's Second Law to visualize gas dispersion in a room.")
    
    col_cfg, col_vis = st.columns([1, 2])
    
    with col_cfg:
        st.markdown("<div class='card'><h4>CFD Parameters</h4></div>", unsafe_allow_html=True)
        diff_steps = st.slider("Time Steps", 10, 500, 100)
        diff_coeff = st.slider("Diffusion Coefficient (D)", 0.1, 1.0, 0.5)
        grid_size = st.selectbox("Grid Resolution", [(15, 15), (25, 25), (50, 50)], index=1)
        st.info("The leak source is at the center of the domain.")
        
        run_cfd = st.button("Run CFD Simulation", use_container_width=True)
        
    with col_vis:
        if run_cfd:
            with st.spinner("Solving Partial Differential Equations..."):
                grid_result = simulate_2d_diffusion(diff_steps, 0.1, diff_coeff, grid_size)
                
                fig, ax = plt.subplots(figsize=(7, 6))
                im = ax.contourf(grid_result, levels=20, cmap="viridis")
                cbar = plt.colorbar(im, ax=ax, label='Concentration')
                ax.set_title(f"Ammonia Concentration After {diff_steps} Time Steps", 
                           fontsize=12, fontweight='bold')
                ax.set_xlabel("X Position")
                ax.set_ylabel("Y Position")
                
                st.pyplot(fig)
        else:
            st.info("Configure parameters and click 'Run CFD Simulation' to visualize the diffusion process.")

# =========================================
# THEORY & DOCUMENTATION PAGE
# =========================================
elif navigation == "Theory & Documentation":
    st.markdown("<h2 style='color: #667eea;'>Scientific Theory & Documentation</h2>", unsafe_allow_html=True)
    
    doc_tab1, doc_tab2, doc_tab3 = st.tabs(["VLE Theory", "Thermodynamics", "Diffusion Equations"])
    
    with doc_tab1:
        st.markdown("""
        <div class="card">
            <h4>Vapor-Liquid Equilibrium (VLE)</h4>
            <p>VLE describes the thermodynamic equilibrium between liquid and vapor phases at a given temperature and pressure.</p>
            <h5>Key Equations:</h5>
            <ul>
                <li><strong>Modified Raoult's Law:</strong> yᵢ·P = xᵢ·γᵢ·Pᵢˢᵃᵗ</li>
                <li><strong>Fugacity Criterion:</strong> fᵢᴸ = fᵢᵛ</li>
                <li><strong>Activity Coefficient:</strong> γᵢ describes non-ideal behavior</li>
            </ul>
        </div>
        """, unsafe_allow_html=True)
    
    with doc_tab2:
        st.markdown("""
        <div class="card">
            <h4>Thermodynamic Properties</h4>
            <h5>Antoine Equation for Vapor Pressure:</h5>
            <p>log₁₀(P) = A - B/(C + T)</p>
            <h5>Properties Used:</h5>
            <ul>
                <li>Molar mass: NH₃ = 17.03 g/mol, H₂O = 18.015 g/mol</li>
                <li>Critical temperature and pressure</li>
                <li>Acentric factor for EOS calculations</li>
            </ul>
        </div>
        """, unsafe_allow_html=True)
    
    with doc_tab3:
        st.markdown("""
        <div class="card">
            <h4>Diffusion & Transport</h4>
            <h5>Fick's Second Law (1D/2D):</h5>
            <p>∂C/∂t = D∇²C</p>
            <h5>Numerical Methods:</h5>
            <ul>
                <li>Finite Difference Method (FDM)</li>
                <li>Explicit time stepping</li>
                <li>Dirichlet boundary conditions</li>
                <li>Stability criterion: Fo = D·Δt/(Δx)² < 0.25</li>
            </ul>
        </div>
        """, unsafe_allow_html=True)

# =========================================
# PERFORMANCE ANALYSIS PAGE
# =========================================
elif navigation == "Performance Analysis":
    st.markdown("<h2 style='color: #667eea;'>System Performance Analysis</h2>", unsafe_allow_html=True)
    
    perf_tab1, perf_tab2, perf_tab3 = st.tabs(["Sensitivity Analysis", "Phase Diagram", "Efficiency Metrics"])
    
    with perf_tab1:
        st.markdown("<h4>Temperature Sensitivity</h4>", unsafe_allow_html=True)
        temp_range = np.linspace(0, 150, 30)
        p_fixed = 1.0
        z_fixed = 0.5
        
        results = []
        for t in temp_range:
            res = perform_flash_calculation(t + 273.15, p_fixed, z_fixed)
            results.append(res.get('vapor_fraction', 0))
        
        fig, ax = plt.subplots(figsize=(10, 5))
        ax.plot(temp_range, results, color='#667eea', linewidth=3, marker='o', markersize=4)
        ax.fill_between(temp_range, results, color='#667eea', alpha=0.2)
        ax.set_xlabel("Temperature (°C)", fontsize=11, fontweight='bold')
        ax.set_ylabel("Vapor Fraction", fontsize=11, fontweight='bold')
        ax.set_title("Temperature Effect on Vapor Fraction", fontsize=12, fontweight='bold')
        ax.grid(True, alpha=0.3)
        st.pyplot(fig)
    
    with perf_tab2:
        st.markdown("<h4>Composition Sensitivity</h4>", unsafe_allow_html=True)
        z_range = np.linspace(0, 1, 30)
        t_fixed = 25 + 273.15
        p_fixed = 1.0
        
        vap_frac_data = []
        for z in z_range:
            res = perform_flash_calculation(t_fixed, p_fixed, z)
            vap_frac_data.append(res.get('vapor_fraction', 0))
        
        fig, ax = plt.subplots(figsize=(10, 5))
        ax.plot(z_range, vap_frac_data, color='#fd79a8', linewidth=3, marker='s', markersize=4)
        ax.fill_between(z_range, vap_frac_data, color='#fd79a8', alpha=0.2)
        ax.set_xlabel("Feed NH3 Mole Fraction", fontsize=11, fontweight='bold')
        ax.set_ylabel("Vapor Fraction", fontsize=11, fontweight='bold')
        ax.set_title("Feed Composition Effect", fontsize=12, fontweight='bold')
        ax.grid(True, alpha=0.3)
        st.pyplot(fig)
    
    with perf_tab3:
        st.markdown("""
        <div class="card">
            <h4>Key Performance Indicators</h4>
        </div>
        """, unsafe_allow_html=True)
        
        col_kpi1, col_kpi2, col_kpi3 = st.columns(3)
        
        with col_kpi1:
            st.markdown(f"""
            <div class="metric-box">
                <div>Selectivity Range</div>
                <div style='font-size: 1.3em;'>0.0 - 1.0</div>
            </div>
            """, unsafe_allow_html=True)
        
        with col_kpi2:
            st.markdown(f"""
            <div class="metric-box">
                <div>Temperature Range</div>
                <div style='font-size: 1.3em;'>0 - 150°C</div>
            </div>
            """, unsafe_allow_html=True)
        
        with col_kpi3:
            st.markdown(f"""
            <div class="metric-box">
                <div>Pressure Range</div>
                <div style='font-size: 1.3em;'>0.1 - 50 Bar</div>
            </div>
            """, unsafe_allow_html=True)

# =========================================
# FOOTER - Display on all pages
# =========================================
st.markdown("---")
st.markdown("""
    <div class="footer">
        <p style='font-size: 1.1em; font-weight: bold;'>Ammonia-Water Process Simulator</p>
        <p>Built with passion and precision by <strong>Ektedar Ahmad</strong></p>
        <p style='font-size: 0.85em; margin-top: 10px;'>© 2026 | Advanced Thermodynamics & CFD Analysis</p>
        <p style='font-size: 0.85em; margin-top: 5px;'>Powered by Python, Streamlit & NumPy</p>
    </div>
""", unsafe_allow_html=True)
