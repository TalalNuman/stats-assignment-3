# =============================================================================
# STUDENT TEMPLATE: ROBUST TRACKING WITH NON-GAUSSIAN NOISE
#
# Author: Name 
# Date: October 29, 2025
#
# Instructions:
# Implement the EKF, UKF, and Particle Filter from scratch.
# Focus on handling non-Gaussian outliers in measurements.
# DO NOT MODIFY any function marked "(DO NOT MODIFY)".
# =============================================================================

import numpy as np
import matplotlib.pyplot as plt
from scipy.stats import norm

# --- Configuration ---
N_STEPS = 50
DT = 1.0
OUTLIER_PROB = 0.05

# Process noise: v_k ~ N(0, 0.04)
PROCESS_NOISE_VAR = 0.04

# Measurement noise (inlier): n_k ~ N(0, 0.25)
MEAS_NOISE_VAR = 0.25

# PF Parameters
N_PARTICLES = 200

# Initial state
TRUE_INIT_POS = 0.0
INIT_UNCERTAINTY = 2.0

# --- Simulation Functions (DO NOT MODIFY) ---
def simulate_ground_truth(n_steps, dt, proc_var):
    pos = TRUE_INIT_POS
    truth = []
    for _ in range(n_steps):
        pos += 1.0 + np.random.normal(0, np.sqrt(proc_var))
        truth.append(pos)
    return np.array(truth)

def simulate_measurements(truth, meas_var, outlier_prob):
    z = []
    for p in truth:
        if np.random.rand() < outlier_prob:
            z.append(np.random.uniform(0, 10))  # Outlier
        else:
            z.append(p + np.random.normal(0, np.sqrt(meas_var)))
    return np.array(z)

# =============================================================================
# TODO: IMPLEMENT FILTERS BELOW
# =============================================================================

# EKF Functions
def ekf_predict(x, P, dt, Q):
    """
    Predict step for EKF in 1D.
    x: scalar state estimate
    P: scalar covariance
    Returns: (x_pred, P_pred)
    """
    x_pred = 0.0
    P_pred = 0.0
    # TODO: Implement prediction for p_k = p_{k-1} + 1.0
    # Process model: p_k = p_{k-1} + 1.0 (constant velocity of 1.0)
    # State transition: x_pred = x + 1.0
    x_pred = x + 1.0
    # Covariance prediction: P_pred = P + Q (since Jacobian F = 1 for this model)
    P_pred = P + Q
    return x_pred, P_pred

def ekf_update(x_pred, P_pred, z, R):
    """
    Update step for EKF in 1D.
    Measurement model: h(x) = x
    Returns: (x_post, P_post)
    """
    x_post = 0.0
    P_post = 0.0
    # TODO: Implement standard EKF update
    # Measurement model h(x) = x, so H = 1
    H = 1.0
    # Predicted measurement
    z_pred = x_pred  # h(x_pred) = x_pred
    # Innovation
    y = z - z_pred
    # Innovation covariance
    S = H * P_pred * H + R  # For scalar: S = P_pred + R
    # Kalman gain
    K = P_pred * H / S  # For scalar: K = P_pred / S
    # Update state
    x_post = x_pred + K * y
    # Update covariance
    P_post = (1 - K * H) * P_pred  # For scalar: P_post = (1 - K) * P_pred
    return x_post, P_post

# UKF Functions
def generate_1d_sigma_points(x, P, alpha=1.0, kappa=0.0):
    """
    Generate 3 sigma points for 1D state.
    Returns: (sigma_points, Wm, Wc)
    """
    sigma_points = np.zeros(3)
    Wm = np.zeros(3)
    Wc = np.zeros(3)
    # TODO: Implement sigma point generation (Slide 47, 61)
    n = 1  # 1D state
    lambda_ = alpha**2 * (n + kappa) - n
    # For 1D, we have 3 sigma points: x0, x1, x2
    sigma_points[0] = x
    sqrt_P = np.sqrt((n + lambda_) * P)
    sigma_points[1] = x + sqrt_P
    sigma_points[2] = x - sqrt_P
    # Weights
    Wm[0] = lambda_ / (n + lambda_)
    Wc[0] = lambda_ / (n + lambda_) + (1 - alpha**2)
    Wm[1] = 1 / (2 * (n + lambda_))
    Wc[1] = 1 / (2 * (n + lambda_))
    Wm[2] = 1 / (2 * (n + lambda_))
    Wc[2] = 1 / (2 * (n + lambda_))
    return sigma_points, Wm, Wc

def ukf_predict(sigma_points, Wm, Wc, Q):
    """
    Predict step for UKF.
    Process model: f(x) = x + 1.0
    Returns: (x_pred, P_pred, pred_points)
    """
    x_pred = 0.0
    P_pred = 0.0
    pred_points = np.zeros_like(sigma_points)
    # TODO: Propagate sigma points and recombine
    # Process model: f(x) = x + 1.0
    for i in range(len(sigma_points)):
        pred_points[i] = sigma_points[i] + 1.0
    # Recombine: weighted mean
    x_pred = np.sum(Wm * pred_points)
    # Recombine: weighted covariance
    P_pred = Q  # Start with process noise
    for i in range(len(pred_points)):
        dx = pred_points[i] - x_pred
        P_pred += Wc[i] * dx * dx
    return x_pred, P_pred, pred_points

def ukf_update(x_pred, P_pred, pred_points, Wm, Wc, z, R):
    """
    Update step for UKF.
    Measurement model: h(x) = x
    Returns: (x_post, P_post)
    """
    x_post = 0.0
    P_post = 0.0
    # TODO: Transform points, compute z_pred, S, Pxz, K, and update
    # Measurement model h(x) = x, so transformation is identity
    z_points = pred_points.copy()  # h(x) = x for all points
    # Predicted measurement mean
    z_pred = np.sum(Wm * z_points)
    # Innovation covariance
    S = R  # Start with measurement noise
    for i in range(len(z_points)):
        dz = z_points[i] - z_pred
        S += Wc[i] * dz * dz
    # Cross-covariance
    Pxz = 0.0
    for i in range(len(pred_points)):
        dx = pred_points[i] - x_pred
        dz = z_points[i] - z_pred
        Pxz += Wc[i] * dx * dz
    # Kalman gain
    K = Pxz / S
    # Innovation
    y = z - z_pred
    # Update state
    x_post = x_pred + K * y
    # Update covariance
    P_post = P_pred - K * S * K
    return x_post, P_post

# Particle Filter Functions
def pf_predict(particles, dt, proc_std):
    """
    Predict step: p_k = p_{k-1} + 1.0 + noise
    """
    predicted = np.zeros_like(particles)
    # TODO: Add process noise ~ N(0, proc_std^2)
    # Process model: p_k = p_{k-1} + 1.0 + noise
    noise = np.random.normal(0, proc_std, size=particles.shape)
    predicted = particles + 1.0 + noise
    return predicted

def pf_update(particles, z, meas_std):
    """
    Update weights using Gaussian likelihood.
    """
    weights = np.zeros_like(particles)
    # TODO: Compute p(z | particle) = N(z; particle, meas_std^2)
    # Gaussian likelihood: p(z|x) = N(z; x, meas_std^2)
    for i in range(len(particles)):
        weights[i] = norm.pdf(z, loc=particles[i], scale=meas_std)
    # Normalize weights, handling edge case where sum might be zero
    weight_sum = np.sum(weights)
    if weight_sum > 1e-10:  # Avoid division by zero
        weights = weights / weight_sum
    else:
        # If weights are all zero or too small, reset to uniform
        weights = np.ones_like(particles) / len(particles)
    return weights

def pf_resample(particles, weights):
    """
    Resample if N_eff < N/2.
    """
    N = len(particles)
    weight_sq_sum = np.sum(weights ** 2)
    if weight_sq_sum > 1e-10:
        N_eff = 1.0 / weight_sq_sum
    else:
        N_eff = 0  # Force resampling if weights are degenerate
    if N_eff < N / 2:
        indices = np.random.choice(N, size=N, p=weights)
        particles = particles[indices]
        weights = np.ones(N) / N
    return particles, weights

# =============================================================================
# Main Execution (DO NOT MODIFY)
# =============================================================================
if __name__ == '__main__':
    truth = simulate_ground_truth(N_STEPS, DT, PROCESS_NOISE_VAR)
    measurements = simulate_measurements(truth, MEAS_NOISE_VAR, OUTLIER_PROB)

    # Initialize filters
    x0 = truth[0] + np.random.normal(0, INIT_UNCERTAINTY)
    P0 = INIT_UNCERTAINTY ** 2

    # EKF
    x_ekf, P_ekf = x0, P0
    hist_ekf = []

    # UKF
    x_ukf, P_ukf = x0, P0
    hist_ukf = []

    # PF
    particles = np.random.normal(x0, INIT_UNCERTAINTY, N_PARTICLES)
    weights = np.ones(N_PARTICLES) / N_PARTICLES
    hist_pf = []

    for k in range(N_STEPS):
        z = measurements[k]

        # EKF
        x_ekf, P_ekf = ekf_predict(x_ekf, P_ekf, DT, PROCESS_NOISE_VAR)
        x_ekf, P_ekf = ekf_update(x_ekf, P_ekf, z, MEAS_NOISE_VAR)
        hist_ekf.append(x_ekf)

        # UKF
        sig, Wm, Wc = generate_1d_sigma_points(x_ukf, P_ukf)
        x_ukf, P_ukf, pred_sig = ukf_predict(sig, Wm, Wc, PROCESS_NOISE_VAR)
        x_ukf, P_ukf = ukf_update(x_ukf, P_ukf, pred_sig, Wm, Wc, z, MEAS_NOISE_VAR)
        hist_ukf.append(x_ukf)

        # PF
        particles = pf_predict(particles, DT, np.sqrt(PROCESS_NOISE_VAR))
        weights = pf_update(particles, z, np.sqrt(MEAS_NOISE_VAR))
        x_pf = np.sum(particles * weights)
        hist_pf.append(x_pf)
        particles, weights = pf_resample(particles, weights)

    hist_ekf = np.array(hist_ekf)
    hist_ukf = np.array(hist_ukf)
    hist_pf = np.array(hist_pf)

    # Plotting
    plt.figure(figsize=(12, 6))
    plt.plot(truth, 'k-', label='Ground Truth', linewidth=2)
    plt.scatter(range(N_STEPS), measurements, c='red', s=20, label='Measurements (with outliers)')
    plt.plot(hist_ekf, 'g--', label='EKF')
    plt.plot(hist_ukf, 'r-.', label='UKF')
    plt.plot(hist_pf, 'b-', linewidth=2, label='Particle Filter')
    plt.xlabel('Time Step')
    plt.ylabel('Position')
    plt.title('Filter Comparison Under Non-Gaussian Noise')
    plt.legend()
    plt.grid(True)
    # Save the plot
    plt.savefig('outlier_robustness.png', dpi=150, bbox_inches='tight')
    print("\n✓ Plot saved: outlier_robustness.png")
    plt.show()  # Still show for immediate viewing

    # Errors
    err_ekf = np.abs(hist_ekf - truth)
    err_ukf = np.abs(hist_ukf - truth)
    err_pf = np.abs(hist_pf - truth)

    print(f"EKF RMSE: {np.sqrt(np.mean(err_ekf**2)):.3f}")
    print(f"UKF RMSE: {np.sqrt(np.mean(err_ukf**2)):.3f}")
    print(f"PF RMSE:  {np.sqrt(np.mean(err_pf**2)):.3f}")