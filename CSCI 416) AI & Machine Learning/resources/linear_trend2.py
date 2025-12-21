#-----------------------------------------------------------------
# Do not alter code in this block!

import matplotlib.pyplot as plt
import numpy as np

# Set the RNG in a known state for reproducible results.
rng = np.random.Generator(np.random.PCG64(42))

n = 100;
x = np.linspace(0, n, n+1)
x = x[..., None]

# The i-th row of X1 is [1 x[i]].
X1 = np.squeeze(np.array([np.ones([n+1,1]), x])).T
#-----------------------------------------------------------------

# Parabolic fit.
X2 = np.squeeze(np.array([np.ones([n+1,1]), x, x**2])).T

# Form the normal operator(s)
N1 = X1.T @ X1
N2 = X2.T @ X2

for k in range(5):
    #----------------------------------------------------------------------------------
    # Do not alter the code in this block!    
    y = 2 * x + 42 + 5 * np.cos(np.pi/4 * x)  # A linear trend + a sinusoid.
    y += 0.05 * y * rng.standard_normal([n+1, 1])  # 5% normally distributed noise.

    plt.figure()
    plt.plot(x, y, 'b.-')
    #----------------------------------------------------------------------------------
    
    #---------------------------------
    # Linear fit.

    # Solve the normal equations.
    p1 = np.linalg.solve(N1, X1.T @ y)
    p2 = np.linalg.solve(N2, X2.T @ y)

    # Show the fitted line.
    y1 = X1 @ p1
    plt.plot(x, y1, 'r-')
    y2 = X2 @ p2
    plt.plot(x, y2, 'r-')

    # Show the extrapolated lines.
    X11 = np.squeeze(np.array([np.ones([n+1,1]), (x+100)])).T 
    y1 = X11 @ p1
    plt.plot(x+100, y1, 'r-')

    X22 = np.squeeze(np.array([np.ones([n+1,1]), (x+100), (x+100)**2])).T 
    y2 = X22 @ p2
    plt.plot(x+100, y2, 'r-')

    plt.show(block=False)  # This prevents the plot from blocking execution.

input("Hit return to exit - ")    
