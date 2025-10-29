# =============================================================================
# STUDENT TEMPLATE: KALMAN & PARTICLE FILTER HOMEWORK
#
# Author: Name
# Date: October 29, 2025
#
# Instructions:
# Fill in the logic for the following functions:
#   - kf_predict
#   - linearized_kf_update
#   - ekf_update
#   - ukf_update
#   - particle_filter_step
#
# You can run this file at any time to see the current output. Initially,
# the filters will not work correctly. As you implement each function,
# you will see the corresponding plots improve.
# =============================================================================

import numpy as np
import matplotlib.pyplot as plt
from scipy.stats import multivariate_normal

# =======================================
# Configuration and System Parameters
# =======================================

# Simulation Parameters
DT = 1.0  # Time step (seconds)
N_STEPS = 100  # Number of time steps

# State Transition Matrix F (Constant Velocity Model)
F = np.array([[1, DT, 0,  0],
              [0,  1, 0,  0],
              [0,  0, 1, DT],
              [0,  0, 0,  1]])

# Process Noise Covariance Q
Q = np.diag([0.1, 0.5, 0.1, 0.5])

# Measurement Noise Covariance R (for polar coordinates)
R_polar = np.diag([1.0**2, (np.pi/180.0)**2])

# Measurement Noise Covariance for the Baseline Linearized KF
R_cartesian = np.diag([1.5**2, 1.5**2])

# Observation Matrix for Baseline KF
H = np.array([[1, 0, 0, 0],
              [0, 0, 1, 0]])

# UKF Parameters
ALPHA = 0.1
BETA = 2.0
KAPPA = 0.0

# --- NEW: Particle Filter Parameters ---
N_PARTICLES = 500  # Number of particles to use
RESAMPLE_THRESHOLD = N_PARTICLES / 2.0  # Threshold for N_eff

# =======================================
# Simulation Functions (DO NOT MODIFY)
# =======================================
def generate_ground_truth(n_steps, dt, F, Q):
    """Generates the true trajectory of the object."""
    truth_states = []
    x_true = np.array([100, 5, 50, -5])  # Initial state [px, vx, py, vy]
    for _ in range(n_steps):
        process_noise = np.random.multivariate_normal(np.zeros(4), Q)
        x_true = F @ x_true + process_noise
        truth_states.append(x_true)
    return np.array(truth_states)

def h_radar(x):
    """Nonlinear measurement function h(x) for radar."""
    px, _, py, _ = x
    rho = np.sqrt(px**2 + py**2)
    theta = np.arctan2(py, px)
    return np.array([rho, theta])

def generate_measurements(truth_states, R):
    """Generates noisy radar measurements from the true states."""
    measurements = []
    for x_true in truth_states:
        z_true = h_radar(x_true)
        meas_noise = np.random.multivariate_normal(np.zeros(2), R)
        z_noisy = z_true + meas_noise
        measurements.append(z_noisy)
    return np.array(measurements)

# =======================================
# Helper Functions (DO NOT MODIFY)
# =======================================
def calculate_jacobian_H(x):
    """Calculates the measurement Jacobian H for the EKF."""
    H_jac = np.zeros((2, 4))
    px, _, py, _ = x
    r_sq = px**2 + py**2
    r = np.sqrt(r_sq)
    if r < 1e-6:
        return H_jac  # Avoid division by zero
    H_jac[0, 0] = px / r
    H_jac[0, 2] = py / r
    H_jac[1, 0] = -py / r_sq
    H_jac[1, 2] = px / r_sq
    return H_jac

def generate_sigma_points(x_hat, P, alpha, kappa):
    """Generates sigma points for the UKF."""
    n = len(x_hat)
    lambda_ = alpha**2 * (n + kappa) - n
    X = np.zeros((n, 2 * n + 1))
    sqrt_P = np.linalg.cholesky((n + lambda_) * P)
    X[:, 0] = x_hat
    for i in range(n):
        X[:, i + 1]     = x_hat + sqrt_P[:, i]
        X[:, i + 1 + n] = x_hat - sqrt_P[:, i]
    return X, lambda_

def calculate_weights(n, alpha, beta, lambda_):
    """Calculates sigma point weights for the UKF."""
    Wm = np.zeros(2 * n + 1)
    Wc = np.zeros(2 * n + 1)
    Wm[0] = lambda_ / (n + lambda_)
    Wc[0] = lambda_ / (n + lambda_) + (1 - alpha**2 + beta)
    for i in range(1, 2 * n + 1):
        Wm[i] = 1 / (2 * (n + lambda_))
        Wc[i] = 1 / (2 * (n + lambda_))
    return Wm, Wc

# =================================================
# TODO: IMPLEMENT THE FILTER FUNCTIONS BELOW
# =================================================

def kf_predict(x_hat, P, F, Q):
    """Predicts the state and the state covariance matrix."""
    x_priori = np.zeros_like(x_hat)
    P_priori = np.zeros_like(P)
    # TODO: Implement the prediction equations.
    # Prediction: x_k|k-1 = F * x_k-1|k-1
    x_priori = F @ x_hat
    # Prediction covariance: P_k|k-1 = F * P_k-1|k-1 * F^T + Q
    P_priori = F @ P @ F.T + Q
    return x_priori, P_priori

def linearized_kf_update(x_priori, P_priori, z_polar, H, R_cart):
    """Update step for the baseline 'linearized' KF."""
    x_post = np.zeros_like(x_priori)
    P_post = np.zeros_like(P_priori)
    # TODO:
    # 1. Convert z_polar to z_cartesian.
    rho, theta = z_polar
    z_cartesian = np.array([rho * np.cos(theta), rho * np.sin(theta)])
    
    # 2. Implement the standard KF update equations.
    # Predicted measurement
    z_pred = H @ x_priori
    # Innovation
    y = z_cartesian - z_pred
    # Innovation covariance
    S = H @ P_priori @ H.T + R_cart
    # Kalman gain
    K = P_priori @ H.T @ np.linalg.inv(S)
    # Update state
    x_post = x_priori + K @ y
    # Update covariance (Joseph form for numerical stability)
    P_post = (np.eye(len(x_priori)) - K @ H) @ P_priori
    return x_post, P_post

def ekf_update(x_priori, P_priori, z, R):
    """Update step for the Extended Kalman Filter."""
    x_post = np.zeros_like(x_priori)
    P_post = np.zeros_like(P_priori)
    # TODO: Implement the EKF update equations using h_radar and calculate_jacobian_H.
    # Predicted measurement using nonlinear function
    z_pred = h_radar(x_priori)
    # Innovation
    y = z - z_pred
    # Jacobian of measurement function
    H = calculate_jacobian_H(x_priori)
    # Innovation covariance
    S = H @ P_priori @ H.T + R
    # Kalman gain
    K = P_priori @ H.T @ np.linalg.inv(S)
    # Update state
    x_post = x_priori + K @ y
    # Update covariance (Joseph form for numerical stability)
    P_post = (np.eye(len(x_priori)) - K @ H) @ P_priori
    return x_post, P_post

def ukf_update(x_priori, P_priori, z, h_func, R, alpha, beta, kappa):
    """Update step for the Unscented Kalman Filter."""
    x_post = np.zeros_like(x_priori)
    P_post = np.zeros_like(P_priori)
    # TODO: Implement the full UKF update logic.
    # Generate sigma points from prior state
    X, lambda_ = generate_sigma_points(x_priori, P_priori, alpha, kappa)
    n = len(x_priori)
    Wm, Wc = calculate_weights(n, alpha, beta, lambda_)
    
    # Transform sigma points through measurement function
    Z = np.zeros((len(z), 2 * n + 1))
    for i in range(2 * n + 1):
        Z[:, i] = h_func(X[:, i])
    
    # Predicted measurement mean
    z_pred = np.zeros(len(z))
    for i in range(2 * n + 1):
        z_pred += Wm[i] * Z[:, i]
    
    # Predicted measurement covariance
    S = R.copy()
    for i in range(2 * n + 1):
        dz = Z[:, i] - z_pred
        S += Wc[i] * np.outer(dz, dz)
    
    # Cross-covariance between state and measurement
    Pxz = np.zeros((n, len(z)))
    for i in range(2 * n + 1):
        dx = X[:, i] - x_priori
        dz = Z[:, i] - z_pred
        Pxz += Wc[i] * np.outer(dx, dz)
    
    # Kalman gain
    K = Pxz @ np.linalg.inv(S)
    
    # Innovation
    y = z - z_pred
    
    # Update state
    x_post = x_priori + K @ y
    
    # Update covariance
    P_post = P_priori - K @ S @ K.T
    return x_post, P_post

def particle_filter_step(particles, weights, z_k, F, Q, R_polar):
    """
    Performs one step of the SIR Particle Filter.
    
    Args:
        particles: (N_PARTICLES, 4) array of current particles.
        weights: (N_PARTICLES,) array of current weights.
        z_k: (2,) current measurement [rho, theta].
        F, Q: Process model matrices.
        R_polar: (2,2) measurement noise covariance.
    
    Returns:
        particles: Updated/resampled particles.
        weights: Updated weights (uniform if resampled).
        x_est: State estimate as weighted mean (computed BEFORE resampling).
    """
    x_est = np.zeros(particles.shape[1])
    N = len(particles)
    
    # 1. Prediction: For each particle, compute F @ particle + noise ~ N(0, Q)
    for i in range(N):
        process_noise = np.random.multivariate_normal(np.zeros(4), Q)
        particles[i] = F @ particles[i] + process_noise
    
    # 2. Weighting: 
    new_weights = np.zeros(N)
    for i in range(N):
        # a) Compute predicted measurement: h_radar(particle)
        z_pred = h_radar(particles[i])
        # b) Compute innovation = z_k - h_radar(particle)
        innovation = z_k - z_pred
        # c) Compute likelihood = multivariate_normal.pdf(innovation, mean=[0,0], cov=R_polar)
        likelihood = multivariate_normal.pdf(innovation, mean=np.zeros(2), cov=R_polar)
        new_weights[i] = weights[i] * likelihood
    
    # 3. Normalize weights to sum to 1.
    if np.sum(new_weights) > 0:
        weights = new_weights / np.sum(new_weights)
    else:
        # If all weights are zero, reset to uniform
        weights = np.ones(N) / N
    
    # 4. Compute state estimate x_est as weighted average of PREDICTED particles.
    x_est = np.average(particles, weights=weights, axis=0)
    
    # 5. Resampling: 
    # a) Compute N_eff = 1 / sum(weights^2)
    N_eff = 1.0 / np.sum(weights ** 2)
    # b) If N_eff < N_PARTICLES / 2, resample using np.random.choice with p=weights
    if N_eff < N_PARTICLES / 2.0:
        indices = np.random.choice(N, size=N, p=weights)
        particles = particles[indices]
        # c) If resampled, reset weights to 1/N_PARTICLES
        weights = np.ones(N) / N
    
    return particles, weights, x_est

# =================================================
# Main Execution Block (DO NOT MODIFY)
# =================================================
if __name__ == '__main__':
    # 1. Generate Data
    truth_states = generate_ground_truth(N_STEPS, DT, F, Q)
    measurements = generate_measurements(truth_states, R_polar)

    # 2. Initialize Filters
    x0 = truth_states[0] + np.random.normal(0, 5, 4)
    P0 = np.diag([10, 1, 10, 1])
    
    x_kf, P_kf = x0.copy(), P0.copy()
    x_ekf, P_ekf = x0.copy(), P0.copy()
    x_ukf, P_ukf = x0.copy(), P0.copy()

    # --- Initialize Particle Filter ---
    particles_pf = np.random.multivariate_normal(x0, P0, size=N_PARTICLES)
    weights_pf = np.ones(N_PARTICLES) / N_PARTICLES
    
    history_kf = [x_kf]
    history_ekf = [x_ekf]
    history_ukf = [x_ukf]
    history_pf = [np.average(particles_pf, weights=weights_pf, axis=0)]

    # 3. Main Filter Loop
    for k in range(N_STEPS):
        z_k = measurements[k]

        # Prediction (shared for KF, EKF, UKF)
        x_kf_priori, P_kf_priori = kf_predict(x_kf, P_kf, F, Q)
        x_ekf_priori, P_ekf_priori = kf_predict(x_ekf, P_ekf, F, Q)
        x_ukf_priori, P_ukf_priori = kf_predict(x_ukf, P_ukf, F, Q)

        # Update
        x_kf, P_kf = linearized_kf_update(x_kf_priori, P_kf_priori, z_k, H, R_cartesian)
        x_ekf, P_ekf = ekf_update(x_ekf_priori, P_ekf_priori, z_k, R_polar)
        x_ukf, P_ukf = ukf_update(x_ukf_priori, P_ukf_priori, z_k, h_radar, R_polar, ALPHA, BETA, KAPPA)
        
        # --- Particle Filter Step ---
        particles_pf, weights_pf, x_pf = particle_filter_step(particles_pf, weights_pf, z_k, F, Q, R_polar)

        # Store history
        history_kf.append(x_kf)
        history_ekf.append(x_ekf)
        history_ukf.append(x_ukf)
        history_pf.append(x_pf)

    # Convert to numpy arrays
    history_kf = np.array(history_kf)
    history_ekf = np.array(history_ekf)
    history_ukf = np.array(history_ukf)
    history_pf = np.array(history_pf)
    
    # For plotting measurements
    meas_cart = np.array([[z[0] * np.cos(z[1]), z[0] * np.sin(z[1])] for z in measurements])

    # 4. Calculate Errors
    error_kf = np.linalg.norm(history_kf[:-1, [0, 2]] - truth_states[:, [0, 2]], axis=1)
    error_ekf = np.linalg.norm(history_ekf[:-1, [0, 2]] - truth_states[:, [0, 2]], axis=1)
    error_ukf = np.linalg.norm(history_ukf[:-1, [0, 2]] - truth_states[:, [0, 2]], axis=1)
    error_pf = np.linalg.norm(history_pf[:-1, [0, 2]] - truth_states[:, [0, 2]], axis=1)

    # 5. Compute Final MSE for Each Filter
    mse_kf = np.mean(error_kf**2)
    mse_ekf = np.mean(error_ekf**2)
    mse_ukf = np.mean(error_ukf**2)
    mse_pf = np.mean(error_pf**2)

    print("=== Final Mean Squared Error (MSE) Comparison ===")
    print(f"Baseline KF MSE: {mse_kf:.4f}")
    print(f"EKF MSE:          {mse_ekf:.4f}")
    print(f"UKF MSE:          {mse_ukf:.4f}")
    print(f"Particle Filter MSE: {mse_pf:.4f}")
    print("\nLower MSE indicates better overall tracking performance.")

    # 6. Plotting
    plt.style.use('seaborn-v0_8-whitegrid')
    
    # Plot 1: Trajectories
    fig1, ax1 = plt.subplots(figsize=(12, 9))
    ax1.plot(truth_states[:, 0], truth_states[:, 2], 'k-', linewidth=3, label='Ground Truth')
    ax1.scatter(meas_cart[:, 0], meas_cart[:, 1], s=25, facecolors='none', edgecolors='gray', label='Measurements')
    ax1.plot(history_kf[:, 0], history_kf[:, 2], 'b--', label='Baseline KF')
    ax1.plot(history_ekf[:, 0], history_ekf[:, 2], 'g-', linewidth=1.5, label='EKF')
    ax1.plot(history_ukf[:, 0], history_ukf[:, 2], 'r:', linewidth=2, label='UKF')
    ax1.plot(history_pf[:, 0], history_pf[:, 2], 'm-.', linewidth=1.5, label='Particle Filter')
    ax1.set_xlabel('X Position (m)')
    ax1.set_ylabel('Y Position (m)')
    ax1.set_title('Filter Trajectory Comparison')
    ax1.legend()
    ax1.axis('equal')
    
    # Plot 2: Position Error
    fig2, ax2 = plt.subplots(figsize=(12, 6))
    ax2.plot(error_kf, 'b--', label='Baseline KF Error')
    ax2.plot(error_ekf, 'g-', linewidth=1.5, label='EKF Error')
    ax2.plot(error_ukf, 'r:', linewidth=2, label='UKF Error')
    ax2.plot(error_pf, 'm-.', linewidth=1.5, label='PF Error')
    ax2.set_xlabel('Time Step')
    ax2.set_ylabel('Euclidean Position Error (m)')
    ax2.set_title('Filter Position Error Over Time')
    ax2.legend()
    
    plt.tight_layout()
    # Save the plots instead of/in addition to showing
    fig1.savefig('trajectory_comparison.png', dpi=150, bbox_inches='tight')
    fig2.savefig('position_error.png', dpi=150, bbox_inches='tight')
    print("\n✓ Plots saved: trajectory_comparison.png and position_error.png")
    plt.show()  # Still show for immediate viewing