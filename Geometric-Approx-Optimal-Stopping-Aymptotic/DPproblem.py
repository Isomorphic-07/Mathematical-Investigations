import numpy as np
import matplotlib.pyplot as plt
import math

def threshold_values(max_sides, increment):
    V = {}
    V[increment] = (increment + 1)/2
    
    for n in range(2*increment, max_sides + 1, increment):
        V[n] = (n+1)/2 + (V[n-increment]**2 - V[n-increment])/(2*n) 
    return V

def geometric_prop(max_sides, increment):
    if max_sides - increment == 0:
        return 0
    return 1 - math.sqrt((2*increment)/(max_sides-increment))

max_sides = 100000
increment = 5
V = threshold_values(max_sides, increment)
x = np.array(sorted(V.keys()))
y_1 = np.array([V[k] for k in x]) 
y_2 = np.array([V[k]/k for k in x]) 
y_3 = np.array([V[k] - (k+1)/2 for k in x])
y_4 = np.diff(y_3) / np.diff(x)
y_5 = np.array([geometric_prop(k, increment) for k in x])


fig, (ax1, ax2, ax3, ax4) = plt.subplots(1,4, figsize = (10,4))
ax1.plot(x, y_1, 'b-')
ax1.set_title('Optimal Value Function $V_N$')
ax1.set_xlabel("Number of sides $N$")
ax1.set_ylabel("$V_N$")

ax2.plot(x, y_2, 'r-', label='$V_N/N$ (DP computed)')
ax2.plot(x, y_5, 'b--', label='Geometric proportion') 
ax2.set_title('Optimal Value Function Ratio $V_N/N$')
ax2.set_xlabel("Number of sides $N$")
ax2.set_ylabel("$V_N / N$")
ax2.legend(loc='best')

ax3.plot(x, y_3, 'r-')
ax3.set_title('Hyperbolic Term of $V_N$')
ax3.set_xlabel("Number of sides $N$")
ax3.set_ylabel("$V_N - (N+1)/2 $")

ax4.plot(x[1:], y_4, 'g-')
ax4.set_title('Derivative of Hyperbolic Term of $V_N$')
ax4.set_xlabel("Number of sides $N$")
ax4.set_ylabel("$d/dN(V_N - (N+1)/2) $")

plt.tight_layout(rect=[0, 0.03, 1, 0.95])

"""
plt.plot(x, y_2, 'r-', label='$V_N/N$ (computed)')
plt.plot(x, y_5, 'b--', label='Theoretical bound') 
plt.title('Optimal Value Function Ratio $V_N/N$')
plt.xlabel("Number of sides $N$")
plt.ylabel("$V_N / N$")
plt.legend(loc='best')
"""
plt.show()