import numpy as np
import matplotlib.pyplot as plt

# ============================================================
# Revised Model G / SQK-inspired tunneling analogue
# Single scalar field with:
# - drift to the right
# - diffusion
# - nonlinear self-limiting gain
# - barrier damping
# - right-side recovery/trap region
# ============================================================

# ----------------------------
# Grid and time settings
# ----------------------------
L = 200.0
Nx = 900
dx = L / Nx
x = np.linspace(0, L, Nx)

dt = 0.01
steps = 5000
save_every = 250

# ----------------------------
# Field parameters
# ----------------------------
D = 0.25          # diffusion
c = 1.0           # rightward drift
g0 = 0.18         # background gain
s = 0.20          # nonlinear saturation

# ----------------------------
# Barrier settings
# ----------------------------
barrier_center = 105.0
barrier_width = 4.0
barrier_height = 0.40

alpha = barrier_height * np.exp(-0.5 * ((x - barrier_center) / barrier_width) ** 2)

# ----------------------------
# Right-side "trap / re-formation" region
# ----------------------------
trap_center = 145.0
trap_width = 15.0
trap_depth = 0.18

trap = trap_depth * np.exp(-0.5 * ((x - trap_center) / trap_width) ** 2)

# effective local growth profile
growth = g0 - alpha + trap

# ----------------------------
# Initial packet
# ----------------------------
u = 1.1 * np.exp(-0.5 * ((x - 45.0) / 6.0) ** 2)

# ----------------------------
# Helpers
# ----------------------------
def laplacian(z):
    out = np.zeros_like(z)
    out[1:-1] = (z[2:] - 2 * z[1:-1] + z[:-2]) / dx**2
    out[0] = out[1]
    out[-1] = out[-2]
    return out

def grad(z):
    out = np.zeros_like(z)
    out[1:-1] = (z[2:] - z[:-2]) / (2 * dx)
    out[0] = out[1]
    out[-1] = out[-2]
    return out

def norm_sq(z):
    return np.sum(z**2) * dx

# ----------------------------
# Diagnostics
# ----------------------------
snapshots = []
times = []

left_mask = x < (barrier_center - 2 * barrier_width)
barrier_mask = np.abs(x - barrier_center) <= 2 * barrier_width
right_mask = x > (barrier_center + 2 * barrier_width)

initial_norm = norm_sq(u)

T_series = []
R_series = []
B_series = []
peak_right_series = []

# ----------------------------
# Time integration
# ----------------------------
for n in range(steps):
    Lu = laplacian(u)
    Gu = grad(u)

    du = D * Lu - c * Gu + (growth - s * u**2) * u
    u = u + dt * du

    u = np.clip(u, 0.0, 3.0)

    if n % save_every == 0:
        t = n * dt
        snapshots.append(u.copy())
        times.append(t)

        T = np.sum(u[right_mask]**2) * dx / initial_norm
        R = np.sum(u[left_mask]**2) * dx / initial_norm
        B = np.sum(u[barrier_mask]**2) * dx / initial_norm
        peak_right = np.max(u[right_mask]) if np.any(right_mask) else 0.0

        T_series.append(T)
        R_series.append(R)
        B_series.append(B)
        peak_right_series.append(peak_right)

# ----------------------------
# Final diagnostics
# ----------------------------
final_T = T_series[-1]
final_R = R_series[-1]
final_B = B_series[-1]
final_peak_right = peak_right_series[-1]

print("Final diagnostics")
print(f"Transmission fraction T ~ {final_T:.4f}")
print(f"Reflection fraction   R ~ {final_R:.4f}")
print(f"Barrier occupancy     B ~ {final_B:.4f}")
print(f"Peak beyond barrier   = {final_peak_right:.4f}")

if final_peak_right > 0.15 and final_T > 0.03:
    print("Interpretation: visible re-formation beyond barrier (tunneling analogue).")
elif final_T > 0.005:
    print("Interpretation: weak partial transmission.")
else:
    print("Interpretation: barrier blocks transmission.")

# ----------------------------
# Plot 1: snapshots
# ----------------------------
plt.figure(figsize=(10, 5))
sample_ids = np.linspace(0, len(snapshots) - 1, 8, dtype=int)
for i in sample_ids:
    plt.plot(x, snapshots[i], label=f"t={times[i]:.1f}")

plt.plot(x, alpha / max(alpha.max(), 1e-12), "--", linewidth=1, label="barrier (scaled)")
plt.xlabel("x")
plt.ylabel("u(x,t)")
plt.title("Field packet crossing a suppressive barrier")
plt.legend()
plt.tight_layout()
plt.show()

# ----------------------------
# Plot 2: diagnostics
# ----------------------------
plt.figure(figsize=(10, 5))
plt.plot(times, T_series, label="Transmission T")
plt.plot(times, R_series, label="Reflection R")
plt.plot(times, B_series, label="Barrier occupancy B")
plt.xlabel("time")
plt.ylabel("normalized measure")
plt.title("Transmission / reflection diagnostics")
plt.legend()
plt.tight_layout()
plt.show()

# ----------------------------
# Plot 3: final field + medium profile
# ----------------------------
plt.figure(figsize=(10, 5))
plt.plot(x, u, label="final u")
plt.plot(x, growth, "--", label="growth profile g(x)")
plt.xlabel("x")
plt.ylabel("value")
plt.title("Final field and spatial medium profile")
plt.legend()
plt.tight_layout()
plt.show()
