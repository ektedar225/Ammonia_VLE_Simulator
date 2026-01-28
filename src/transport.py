import numpy as np
import matplotlib.pyplot as plt

def simulate_2d_diffusion(steps: int, dt: float, D: float, grid_size: tuple):
    """
    Simulates Ammonia diffusion in a 2D room using Finite Difference Method.
    
    Args:
        steps: Number of time steps.
        dt: Time step size.
        D: Diffusion Coefficient.
        grid_size: (nx, ny) grid dimensions.
        
    Returns:
        grid: The final concentration grid.
    """
    # Grid Setup
    nx, ny = grid_size
    dx, dy = 1.0, 1.0
    
    # Initialize grid with 0 concentration (Fresh Air)
    u = np.zeros((nx, ny))
    
    # Set the Leak Source at center (High Concentration of Ammonia)
    sx, sy = (nx - 1) // 2, (ny - 1) // 2
    u[sx, sy] = 100.0 
    
    # Time Stepping (Iterative Solution)
    for _ in range(steps):
        u_new = u.copy()
        
        # Finite Difference Formula (Laplacian)
        # u[i,j] depends on neighbors (left, right, up, down)
        u_new[1:-1, 1:-1] = u[1:-1, 1:-1] + D * dt * (
            (u[2:, 1:-1] - 2*u[1:-1, 1:-1] + u[:-2, 1:-1]) / dx**2 +
            (u[1:-1, 2:] - 2*u[1:-1, 1:-1] + u[1:-1, :-2]) / dy**2
        )
        
        # Continuous Leak Source
        u_new[sx, sy] = 100.0 
        u = u_new

    return u