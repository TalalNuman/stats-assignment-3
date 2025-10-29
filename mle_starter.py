# =============================================================================
# STUDENT TEMPLATE: BAYESIAN INFERENCE HOMEWORK
#
# Author: Name 
# Date: October 29, 2025
#
# Instructions:
# Fill in the logic for the following three functions:
#   - log_likelihood
#   - log_prior
#   - log_posterior
#
# You can run this file at any time to see the current output. Initially,
# the MLE/MAP estimates will be incorrect and the plots will be empty.
# As you implement each function, the results will update accordingly.
# =============================================================================

import numpy as np
import matplotlib.pyplot as plt
from scipy.optimize import minimize
from scipy.stats import beta

# --- Scenario Parameters (DO NOT MODIFY) ---
# Data: 15 conversions in 100 trials
k_data = 15
n_data = 100

# Prior: Beta distribution with alpha=10, beta=90
alpha_prior = 10
beta_prior = 90


# =============================================================================
# TODO: IMPLEMENT THE STATISTICAL FUNCTIONS BELOW
# =============================================================================

def log_likelihood(theta, k, n):
    """
    Calculates the log-likelihood for a Binomial model.
    
    Args:
        theta (float or np.array): The conversion rate parameter(s).
        k (int): The number of successes (conversions).
        n (int): The total number of trials.
        
    Returns:
        float or np.array: The log-likelihood value(s).
    """
    # Hint: The formula is proportional to k*log(theta) + (n-k)*log(1-theta).
    # Avoid issues at the boundaries (0 and 1) where log is undefined.
    if np.any(theta <= 0) or np.any(theta >= 1):
        return -np.inf 
        
    # --- YOUR CODE STARTS HERE ---
    # Binomial log-likelihood: L(θ) ∝ θ^k * (1-θ)^(n-k)
    # Log-likelihood: log L(θ) = k*log(θ) + (n-k)*log(1-θ) + constant
    # The constant (binomial coefficient) can be ignored for optimization
    return k * np.log(theta) + (n - k) * np.log(1 - theta)
    
    # --- YOUR CODE ENDS HERE ---


def log_prior(theta, alpha, beta_param):
    """
    Calculates the log of the Beta prior PDF.
    
    Args:
        theta (float or np.array): The conversion rate parameter(s).
        alpha (int): The alpha parameter of the Beta distribution.
        beta_param (int): The beta parameter of the Beta distribution.
        
    Returns:
        float or np.array: The log-prior value(s).
    """
    # Hint: Use the scipy.stats.beta.logpdf() function.
    
    # --- YOUR CODE STARTS HERE ---
    # Beta prior: p(θ) ∝ θ^(α-1) * (1-θ)^(β-1)
    # Use scipy's beta.logpdf function to compute log of Beta PDF
    return beta.logpdf(theta, alpha, beta_param)
    
    # --- YOUR CODE ENDS HERE ---


def log_posterior(theta, k, n, alpha, beta_param):
    """
    Calculates the log-posterior.
    
    Args:
        All parameters from the functions above.
        
    Returns:
        float or np.array: The log-posterior value(s).
    """
    # Hint: Log-posterior is the sum of log-likelihood and log-prior.
    
    # --- YOUR CODE STARTS HERE ---
    # Bayesian inference: Posterior ∝ Likelihood × Prior
    # Log-posterior = log-likelihood + log-prior (plus a constant that's ignored)
    return log_likelihood(theta, k, n) + log_prior(theta, alpha, beta_param)
    
    # --- YOUR CODE ENDS HERE ---


# =============================================================================
# --- Main Execution Block (DO NOT MODIFY) ---
# =============================================================================

if __name__ == '__main__':
    # --- Find MLE Numerically ---
    objective_mle = lambda theta: -log_likelihood(theta, k_data, n_data)
    mle_result = minimize(objective_mle, 0.5, bounds=[(0.001, 0.999)])
    mle_numerical = mle_result.x[0]
    mle_analytical = k_data / n_data
    
    print(f"--- Maximum Likelihood Estimation (MLE) ---")
    print(f"Numerical MLE from your function: {mle_numerical:.4f}")
    print(f"Analytical MLE (k/n): {mle_analytical:.4f}\n")

    # --- Find MAP Numerically ---
    objective_map = lambda theta: -log_posterior(theta, k_data, n_data, alpha_prior, beta_prior)
    map_result = minimize(objective_map, 0.5, bounds=[(0.001, 0.999)])
    map_numerical = map_result.x[0]
    map_analytical = (k_data + alpha_prior - 1) / (n_data + alpha_prior + beta_prior - 2)

    print(f"--- Maximum a Posteriori (MAP) Estimation ---")
    print(f"Numerical MAP from your function: {map_numerical:.4f}")
    print(f"Analytical MAP: {map_analytical:.4f}\n")

    # --- Visualize Everything ---
    theta_range = np.linspace(0.001, 0.4, 1000)
    
    # Calculate values using your functions
    likelihood_vals = np.exp(log_likelihood(theta_range, k_data, n_data))
    prior_vals = np.exp(log_prior(theta_range, alpha_prior, beta_prior))
    posterior_vals = np.exp(log_posterior(theta_range, k_data, n_data, alpha_prior, beta_prior))

    # Normalize for better visualization
    if np.sum(likelihood_vals) > 0:
        likelihood_vals /= np.max(likelihood_vals)
    if np.sum(prior_vals) > 0:
        prior_vals /= np.max(prior_vals)
    if np.sum(posterior_vals) > 0:
        posterior_vals /= np.max(posterior_vals)

    # Create the plot
    try:
        plt.style.use('seaborn-whitegrid')
    except (IOError, NameError, KeyError):
        print("Seaborn-whitegrid style not found, using default.")
        
    fig, ax = plt.subplots(figsize=(12, 7))

    ax.plot(theta_range, likelihood_vals, label='Likelihood (Data)', color='skyblue', lw=2)
    ax.axvline(mle_numerical, color='skyblue', linestyle='--', label=f'MLE = {mle_numerical:.2f}')

    ax.plot(theta_range, prior_vals, label='Prior (Belief)', color='salmon', lw=2)

    ax.plot(theta_range, posterior_vals, label='Posterior (Result)', color='darkgreen', lw=3)
    ax.axvline(map_numerical, color='darkgreen', linestyle='--', label=f'MAP = {map_numerical:.2f}')

    # Formatting
    ax.set_title('Bayesian Inference: Likelihood, Prior, and Posterior', fontsize=16)
    ax.set_xlabel('Conversion Rate ($\theta$)', fontsize=12)
    ax.set_ylabel('Normalized Probability Density', fontsize=12)
    ax.legend(fontsize=11)
    ax.set_xlim(0, 0.4)
    ax.set_ylim(bottom=0)
    plt.savefig('mle_map_results.png', dpi=150, bbox_inches='tight')
    print("\n✓ Plot saved: mle_map_results.png")
    plt.show()