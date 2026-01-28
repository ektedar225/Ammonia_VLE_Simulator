import numpy as np
from src.constants import *

def calculate_vapor_pressure(temp_k: float, component: str) -> float:
    """Calculates Vapor Pressure using Antoine Equation."""
    if component == 'NH3':
        A, B, C = NH3_ANTOINE_A, NH3_ANTOINE_B, NH3_ANTOINE_C
    elif component == 'H2O':
        A, B, C = H2O_ANTOINE_A, H2O_ANTOINE_B, H2O_ANTOINE_C
    else:
        raise ValueError("Invalid component.")
    return 10**(A - (B / (temp_k + C)))

def calculate_activity_coefficients(x_nh3: float, temp_k: float):
    """
    Calculates Activity Coefficients (gamma) using a simplified 2-parameter Margules Model.
    Ammonia-Water is non-ideal; molecules attract each other (Negative deviation).
    """
    # Simplified interaction parameters for NH3-H2O (Approximation)
    A12 = -2.4  # Parameter for NH3 in H2O
    A21 = -1.2  # Parameter for H2O in NH3
    
    x_h2o = 1 - x_nh3
    
    # Margules Equations
    ln_gamma_nh3 = x_h2o**2 * (A12 + 2 * (A21 - A12) * x_nh3)
    ln_gamma_h2o = x_nh3**2 * (A21 + 2 * (A12 - A21) * x_h2o)
    
    return np.exp(ln_gamma_nh3), np.exp(ln_gamma_h2o)

def calculate_k_values(temp_k: float, pressure_bar: float, x_nh3_guess: float = 0.5) -> tuple:
    """
    Calculates K-values considering Non-Ideality.
    K_i = (gamma_i * P_sat_i) / P
    """
    p_sat_nh3 = calculate_vapor_pressure(temp_k, 'NH3')
    p_sat_h2o = calculate_vapor_pressure(temp_k, 'H2O')
    
    # Get Activity Coefficients (Gamma)
    gamma_nh3, gamma_h2o = calculate_activity_coefficients(x_nh3_guess, temp_k)
    
    K_nh3 = (gamma_nh3 * p_sat_nh3) / pressure_bar
    K_h2o = (gamma_h2o * p_sat_h2o) / pressure_bar
    
    return K_nh3, K_h2o