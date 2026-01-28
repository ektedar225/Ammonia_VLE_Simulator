import numpy as np
from scipy.optimize import brentq
from src.thermodynamics import calculate_k_values

def rachford_rice(psi: float, z_nh3: float, K_nh3: float, K_h2o: float) -> float:
    """
    The Rachford-Rice objective function to find Vapor Fraction (psi).
    Sum [ z_i * (K_i - 1) / (1 + psi * (K_i - 1)) ] = 0
    """
    z_h2o = 1.0 - z_nh3
    term1 = (z_nh3 * (K_nh3 - 1)) / (1 + psi * (K_nh3 - 1))
    term2 = (z_h2o * (K_h2o - 1)) / (1 + psi * (K_h2o - 1))
    return term1 + term2

def perform_flash_calculation(temp_k: float, pressure_bar: float, z_nh3: float):
    """
    Determines the phase state and composition of the mixture.
    
    Returns:
        dict: Contains phase status, vapor fraction, liquid composition, vapor composition.
    """
    K_nh3, K_h2o = calculate_k_values(temp_k, pressure_bar)
    
    # Check Phase Stability
    # Sum of (z_i * K_i)
    sum_zk = z_nh3 * K_nh3 + (1 - z_nh3) * K_h2o
    # Sum of (z_i / K_i)
    sum_z_over_k = z_nh3 / K_nh3 + (1 - z_nh3) / K_h2o

    if sum_zk < 1.0:
        return {
            "status": "Subcooled Liquid",
            "vapor_fraction": 0.0,
            "x_nh3": z_nh3, "y_nh3": 0.0
        }
    elif sum_z_over_k < 1.0:
        return {
            "status": "Superheated Vapor",
            "vapor_fraction": 1.0,
            "x_nh3": 0.0, "y_nh3": z_nh3
        }
    else:
        # Two-Phase Region: Solve Rachford-Rice for psi (0 to 1)
        try:
            psi = brentq(rachford_rice, 0.0, 1.0, args=(z_nh3, K_nh3, K_h2o))
        except ValueError:
            psi = 0.5 # Fallback
            
        # Calculate compositions
        x_nh3 = z_nh3 / (1 + psi * (K_nh3 - 1))
        y_nh3 = K_nh3 * x_nh3
        
        return {
            "status": "Two-Phase (Vapor-Liquid Equilibrium)",
            "vapor_fraction": round(psi, 4),
            "x_nh3": round(x_nh3, 4),
            "y_nh3": round(y_nh3, 4)
        }