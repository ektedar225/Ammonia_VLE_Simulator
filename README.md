# Ammonia-Water VLE Simulator

Advanced Thermodynamics, Phase Equilibrium & Spatial Analysis Platform

## Overview

This comprehensive application simulates vapor-liquid equilibrium (VLE), dynamic evaporation processes, and diffusion phenomena for ammonia-water systems. Built as an internship project for IHI Corporation, it provides professional-grade analysis and visualization tools for thermodynamic engineering.

## Features

- **Vapor-Liquid Equilibrium (VLE)** - Calculate equilibrium compositions and phase states using Modified Raoult's Law
- **Real-time Calculations** - Interactive parameter adjustment with instant results
- **Batch Evaporation Simulation** - Time-dependent tank depletion analysis
- **2D CFD Diffusion** - Numerical solution of Fick's Second Law for gas transport
- **Dynamic Visualizations** - Interactive graphs, heatmaps, and phase diagrams
- **Performance Analysis** - Sensitivity studies and system characterization
- **Professional UI** - Beautiful gradient-based interface with responsive design

## Modules

### 1. VLE & Phase Change
Calculate vapor-liquid equilibrium for ammonia-water mixtures at various temperatures and pressures. Get detailed composition analysis with interactive visualizations.

**Features:**
- Adjustable temperature (0-150°C) and pressure (0.1-50 Bar)
- Feed composition control
- Phase distribution pie charts
- Component selectivity analysis

### 2. Batch Evaporation
Simulate time-dependent evaporation of ammonia from tanks using exponential decay models.

**Features:**
- Initial mass configuration
- Evaporation rate constant adjustment
- Mass depletion profiles
- Summary statistics (final mass, mass lost, percentage)

### 3. Diffusion CFD
2D spatial diffusion simulations using Finite Difference Method with configurable grid resolution.

**Features:**
- Time step control (10-500 steps)
- Diffusion coefficient adjustment
- Grid resolution options (15x15, 25x25, 50x50)
- Concentration heatmaps and contour plots

### 4. Theory & Documentation
Scientific background and mathematical formulations.

**Topics:**
- Vapor-Liquid Equilibrium theory
- Thermodynamic properties and equations
- Diffusion equations and numerical methods

### 5. Performance Analysis
System sensitivity analysis and efficiency metrics.

**Analysis:**
- Temperature sensitivity curves
- Composition sensitivity curves
- Key performance indicators

## Technology Stack

- **Python 3.12** - Core programming language
- **Streamlit** - Web application framework
- **NumPy** - Numerical computations
- **Matplotlib & Seaborn** - Data visualization
- **SciPy** - Scientific computing

## Installation

### Requirements
- Python 3.8 or higher
- pip package manager

### Setup

1. Clone the repository:
```bash
git clone https://github.com/ektedar225/Ammonia_VLE_Simulator.git
cd Ammonia_VLE_Simulator
```

2. Install dependencies:
```bash
pip install -r requirements.txt
```

3. Run the application:
```bash
streamlit run app.py
```

4. Access the app:
Open your browser and go to `http://localhost:8501`

## Project Structure

```
Ammonia_VLE_Simulator/
├── app.py                 # Main Streamlit application
├── requirements.txt       # Python dependencies
├── README.md             # This file
└── src/
    ├── __init__.py
    ├── constants.py      # Physical constants and properties
    ├── solver.py         # VLE flash calculation solver
    ├── thermodynamics.py # Thermodynamic models
    └── transport.py      # Diffusion simulation module
```

## Key Modules

### src/solver.py
Implements flash calculations and vapor-liquid equilibrium computations.

```python
perform_flash_calculation(T_k, P_bar, z_nh3)
```

### src/transport.py
Simulates 2D diffusion using Finite Difference Method.

```python
simulate_2d_diffusion(steps, dt, D, grid_size)
```

### src/thermodynamics.py
Calculates vapor pressure and thermodynamic properties.

```python
calculate_vapor_pressure(T)
```

## Scientific Background

### Vapor-Liquid Equilibrium
VLE describes the thermodynamic equilibrium between liquid and vapor phases at given temperature and pressure.

**Modified Raoult's Law:**
```
yᵢ·P = xᵢ·γᵢ·Pᵢˢᵃᵗ
```

### Fick's Second Law
Governs diffusion phenomena in the system.

```
∂C/∂t = D∇²C
```

### Antoine Equation
Used for vapor pressure calculations.

```
log₁₀(P) = A - B/(C + T)
```

## Usage Examples

### Example 1: VLE Calculation at 25°C
1. Select "VLE & Phase Change" from the module menu
2. Set Temperature to 25°C
3. Set Pressure to 1.0 Bar
4. Set Feed NH3 to 0.5 (50%)
5. Click "Calculate Equilibrium"
6. View phase composition and distribution

### Example 2: Tank Evaporation Analysis
1. Select "Batch Evaporation"
2. Set Initial Mass to 100 kg
3. Adjust Evaporation Rate Constant to 0.05
4. Set Simulation Time to 24 hours
5. View depletion profile and statistics

### Example 3: CFD Diffusion
1. Select "Diffusion CFD"
2. Set Time Steps to 200
3. Set Diffusion Coefficient to 0.5
4. Choose Grid Resolution (25x25)
5. Click "Run CFD Simulation"
6. Analyze concentration distribution

## Performance Specifications

- **Temperature Range**: 0 - 150°C
- **Pressure Range**: 0.1 - 50 Bar
- **Feed Composition**: 0.0 - 1.0 (mole fraction)
- **Grid Resolution**: Up to 50x50 points
- **Time Steps**: Up to 500 iterations

## Calculation Methods

### VLE Solver
- Modified Raoult's Law for ideal mixtures
- Activity coefficient corrections for non-ideality
- Flash calculations for two-phase systems
- Bubble point and dew point calculations

### Evaporation Model
- First-order exponential decay
- Continuous source model
- Half-life calculations

### CFD Diffusion
- Finite Difference Method (FDM)
- Explicit time stepping
- Dirichlet boundary conditions
- Stability criterion: Fo = D·Δt/(Δx)² < 0.25

## Design Features

- **Professional UI**: Gradient-based color scheme (#667eea to #764ba2)
- **Responsive Layout**: Works on desktop and tablet devices
- **Dark Mode Compatible**: Optimized for dark/light themes
- **Interactive Controls**: Real-time parameter adjustment
- **Clean Typography**: Clear headings and readable content
- **Session State Management**: Persistent results during session

## Error Handling

The application includes robust error handling for:
- Out-of-range parameters
- Invalid input values
- Calculation convergence issues
- Grid stability violations

## Future Enhancements

- 3D CFD visualizations
- Optimization algorithms for process design
- Export functionality for analysis results
- Multi-component systems support
- Real-time comparison tools
- Database integration for historical data

## Internship Information

**Program**: IHI Corporation 2026 Summer Internship
**Project**: Simulation of Evaporation and Diffusion of Ammonia
**Target**: 2027 Graduates
**Key Skills**: Python, Thermodynamics, Fluid Mechanics

## Developer

**Built by**: Ektedar Ahmad

This project demonstrates proficiency in:
- Python programming and software engineering
- Thermodynamic modeling and calculations
- Computational Fluid Dynamics (CFD)
- Data visualization and scientific computing
- Web application development with Streamlit
- Problem-solving and engineering excellence

## Company Information

**IHI Corporation**
- Website: https://www.ihi.co.jp/en/
- Focus: Advanced engineering and technology solutions
- Mission: "Contribute to the development of society through technology"

## Requirements

```
streamlit>=1.28.0
numpy>=1.24.0
matplotlib>=3.7.0
seaborn>=0.12.0
scipy>=1.10.0
```

## License

This project is developed as part of an internship program at IHI Corporation.

## Contact & Support

For questions or support regarding this simulator, please contact:
- **Developer**: Ektedar Ahmad
- **Organization**: IHI Corporation

## Acknowledgments

- IHI Corporation for the internship opportunity
- Scientific computing community for open-source tools
- Streamlit for excellent web framework

## Citation

If you use this simulator in your research or work, please cite:

```
Ammonia-Water VLE Simulator (2026)
Developed by Ektedar Ahmad
For IHI Corporation Internship Program
https://github.com/ektedar225/Ammonia_VLE_Simulator
```

## Version History

**v1.0.0** (January 2026)
- Initial release
- Core VLE calculations
- Evaporation simulations
- 2D CFD diffusion module
- Performance analysis tools
- Professional web interface

---

**Last Updated**: January 29, 2026
**Status**: Active Development
