"""
Physical constants for the Ammonia-Water system.
Data Source: NIST Chemistry WebBook.
"""

# Antoine Equation Constants (log10(P_bar) = A - B / (T_kelvin + C))
# Component 1: Ammonia (NH3)
NH3_ANTOINE_A = 4.86886
NH3_ANTOINE_B = 1113.928
NH3_ANTOINE_C = -10.409

# Component 2: Water (H2O)
H2O_ANTOINE_A = 5.19621
H2O_ANTOINE_B = 1730.63
H2O_ANTOINE_C = -39.724

# Molecular Weights (g/mol)
MW_NH3 = 17.031
MW_H2O = 18.015

# Critical Properties (for future EOS expansion)
TC_NH3 = 405.40  # Kelvin
PC_NH3 = 113.53  # Bar

TC_H2O = 647.096 # Kelvin
PC_H2O = 220.64  # Bar