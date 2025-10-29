# Guide: Part II & Assignment 3

This guide explains how to run and answer questions for **Part II (MLE/MAP)** and **Assignment 3 (Robust Tracking)**.

---

## 📊 PART II: MLE/MAP Estimation (BuyStuff.com)

### 📁 File: `mle_starter.py`

### 🎯 Assignment Overview
Estimate the conversion rate (θ) of a new green "Complete Purchase" button using:
- **Part A:** MLE (Maximum Likelihood Estimate)
- **Part B:** MAP (Maximum a Posteriori Estimate)
- **Part C:** Visualization of prior, likelihood, and posterior

### 📋 Scenario Details
- **Data:** 15 conversions out of 100 users (k=15, n=100)
- **Prior:** Beta distribution with α=10, β=90 (based on old button's 10% rate)
- **Goal:** Find θ (true conversion rate)

---

### 🚀 How to Run

```bash
python3 mle_starter.py
```

### 📊 Outputs You'll Get

**1. Terminal Output:**
```
--- Maximum Likelihood Estimation (MLE) ---
Numerical MLE from your function: 0.1500
Analytical MLE (k/n): 0.1500

--- Maximum a Posteriori (MAP) Estimation ---
Numerical MAP from your function: 0.1212
Analytical MAP: 0.1212

✓ Plot saved: mle_map_results.png
```

**2. Saved Plot:**
- `mle_map_results.png` - Shows prior, likelihood, posterior, MLE, and MAP

---

### 📝 Answering the Questions

#### **Part A: MLE Implementation**

**What was implemented:**
- `log_likelihood()` function in `mle_starter.py` (lines 37-60)
- Binomial log-likelihood: `log L(θ) = k*log(θ) + (n-k)*log(1-θ)`

**What to mention:**
- "I implemented the log-likelihood for a Binomial model"
- "MLE = k/n = 15/100 = 0.15 (15%)"
- "This is the data-only estimate (ignores prior knowledge)"

**Example answer:**
```
Part A: MLE Implementation

The log-likelihood function was implemented as:
log L(θ) = k*log(θ) + (n-k)*log(1-θ)

Results:
- Numerical MLE: 0.1500
- Analytical MLE: k/n = 15/100 = 0.1500
- Interpretation: Based solely on data, the estimated conversion rate 
  is 15%, meaning 15% of users who see the new button complete a purchase.
```

---

#### **Part B: MAP Implementation**

**What was implemented:**
- `log_prior()` function (lines 63-82) - Beta prior
- `log_posterior()` function (lines 85-102) - Sum of log-likelihood and log-prior

**What to mention:**
- "I implemented the Beta prior using scipy.stats.beta.logpdf()"
- "MAP combines data (likelihood) with prior belief"
- "MAP = (k+α-1)/(n+α+β-2) = (15+10-1)/(100+10+90-2) = 24/198 = 0.1212"
- "MAP is lower than MLE because prior suggests 10% (lower belief)"

**Example answer:**
```
Part B: MAP Implementation

The log-prior and log-posterior functions were implemented:
- log_prior: Uses Beta(α=10, β=90) distribution
- log_posterior: log_likelihood + log_prior

Results:
- Numerical MAP: 0.1212
- Analytical MAP: (k+α-1)/(n+α+β-2) = 24/198 = 0.1212

Comparison:
- MLE = 0.15 (data-only, 15% conversion)
- MAP = 0.1212 (data + prior, 12.12% conversion)
- MAP is lower because prior belief (10% from old button) pulls 
  estimate down toward the prior mean (10%)
```

---

#### **Part C: Visualization**

**What the plot shows:**
- **Blue curve:** Likelihood (data only)
- **Red curve:** Prior (Beta belief)
- **Green curve:** Posterior (combined result)
- **Blue dashed line:** MLE = 0.15
- **Green dashed line:** MAP = 0.1212

**What to analyze:**
1. How prior influences posterior
2. Comparison between MLE and MAP
3. Shape of distributions

**Example answer:**
```
Part C: Visualization Analysis

From mle_map_results.png (Figure X):

1. **Likelihood (Blue):**
   - Centered around MLE = 0.15
   - Represents what the data suggests
   - Peak at 15% conversion rate

2. **Prior (Red):**
   - Beta(10, 90) distribution
   - Centered around 10% (mean = α/(α+β) = 10/100 = 0.1)
   - Represents marketing team's belief based on old button

3. **Posterior (Green):**
   - Combination of likelihood and prior
   - Centered at MAP = 0.1212
   - Lies between MLE (0.15) and prior mean (0.10)
   - Shows how Bayesian inference balances data and prior knowledge

4. **Key Observations:**
   - Posterior is "pulled" toward prior (from 0.15 → 0.1212)
   - This is expected: with only 100 samples, prior has influence
   - With more data, posterior would dominate and move closer to MLE
   - The prior acts as regularization, preventing overfitting to small sample

Conclusion: Bayesian inference successfully combines observational 
data with domain knowledge (prior) to provide a more conservative 
estimate of the conversion rate.
```

---

## 🎯 ASSIGNMENT 3: Robust Tracking with Non-Gaussian Noise

### 📁 File: `pf_starter.py`

### 🎯 Assignment Overview
Compare EKF, UKF, and Particle Filter for 1D robot tracking with **5% outliers** in measurements.

### 📋 Scenario Details
- **State:** 1D position p
- **Process:** p_k = p_{k-1} + 1.0 + v_k, where v_k ~ N(0, 0.04)
- **Measurements:** 
  - 95% of time: p_k + n_k, where n_k ~ N(0, 0.25)
  - 5% of time: Uniform(0, 10) - **OUTLIER!**

---

### 🚀 How to Run

```bash
python3 pf_starter.py
```

### 📊 Outputs You'll Get

**1. Terminal Output:**
```
EKF RMSE: X.XXX
UKF RMSE: X.XXX
PF RMSE:  X.XXX

✓ Plot saved: outlier_robustness.png
```

**2. Saved Plot:**
- `outlier_robustness.png` - Shows ground truth, measurements (red dots = outliers), and all three filter estimates

---

### 📝 Answering the Questions

#### **Question 4: Why do EKF and UKF fail during outlier measurements?**

**What to observe:**
- Look at `outlier_robustness.png`
- Find red dots (outliers) - measurements far from truth
- See how EKF (green dashed) and UKF (red dot-dashed) jump when outliers hit

**Example answer:**
```
Question 4: EKF/UKF Failure with Outliers

From outlier_robustness.png and RMSE values:

1. **Observations:**
   - EKF RMSE: X.XXX (highest/poorest)
   - UKF RMSE: X.XXX (also high)
   - Both filters show large deviations when outliers occur (red dots)

2. **Why They Fail:**

   a) **Gaussian Assumption Violation:**
      * Both EKF and UKF assume measurement noise is Gaussian
      * Outliers (5% Uniform(0,10)) violate this assumption
      * Filters "trust" outliers as valid Gaussian noise
      * This causes incorrect state updates

   b) **EKF Specifically:**
      * Uses linearized measurement model
      * Treats outlier as if it's from N(0, 0.25)
      * Kalman gain incorrectly weights the outlier
      * State estimate jumps toward outlier value

   c) **UKF Specifically:**
      * Propagates sigma points through measurement model
      * Still assumes Gaussian measurement distribution
      * Innovation covariance S includes outlier as if normal
      * Kalman gain pulls estimate toward outlier

3. **Mathematical Explanation:**
   - Both filters compute: K = P_xy * S⁻¹
   - When outlier occurs, innovation y = z_outlier - predicted is large
   - But S (covariance) is based on Gaussian noise → underestimates uncertainty
   - Result: Large Kalman gain → too much weight on outlier

Conclusion: EKF and UKF fail because they assume Gaussian noise, 
but outliers violate this assumption, causing filters to incorrectly 
trust bad measurements.
```

---

#### **Question 5: Why does PF remain robust?**

**What to observe:**
- PF (blue solid line) in `outlier_robustness.png`
- PF should track better despite outliers
- Check PF RMSE vs EKF/UKF RMSE

**Example answer:**
```
Question 5: PF Robustness to Outliers

From outlier_robustness.png and RMSE:
- PF RMSE: X.XXX (lowest/best)
- PF (blue line) maintains tracking even when outliers occur

Why PF is Robust:

1. **No Distributional Assumption:**
   * PF doesn't assume Gaussian or any specific distribution
   * Can represent arbitrary distributions
   * Not constrained by parametric assumptions

2. **Weight-Based Filtering (Key Mechanism):**
   * When outlier occurs, PF computes likelihood for each particle
   * Particles far from outlier get LOW weights
   * Particles near true state keep HIGH weights
   * Outlier doesn't corrupt entire estimate

3. **Full Distribution Representation:**
   * PF maintains 200 particles (N_PARTICLES = 200)
   * Represents full posterior distribution
   * Not just mean + covariance (like EKF/UKF)
   * Can handle multi-modal, heavy-tailed distributions

4. **Resampling Fear:**
   * After weighting, resampling eliminates low-weight particles
   * Outliers create particles with extremely low weights
   * These get eliminated during resampling
   * Only good particles survive and are replicated

5. **Example:**
   * Outlier at position 8.0 (but true position is 5.0)
   * EKF/UKF: Treat as valid → estimate jumps toward 8.0
   * PF: Particles near 5.0 get high likelihood, near 8.0 get near-zero
   * After resampling: Most particles remain near 5.0
   * Result: Estimate stays near truth, outlier has minimal impact

Conclusion: PF remains robust because it makes no distributional 
assumptions and uses weight-based filtering that naturally down-weights 
outliers without treating them as valid measurements.
```

---

#### **Question 6: How does resampling help PF recover after an outlier?**

**Reference code:**
- Lines 212-226 in `pf_starter.py`
- Lines 217-225: Resampling logic

**Example answer:**
```
Question 6: Resampling and Recovery

How Resampling Helps PF Recover:

1. **Weight Calculation After Outlier:**
   * When outlier occurs, particles compute likelihood p(z|x)
   * Particles consistent with true state: HIGH likelihood → HIGH weight
   * Particles near outlier: LOW likelihood → LOW weight
   * Example: True position = 5.0, Outlier = 8.0
     - Particle at 5.0: weight ≈ 0.8 (high)
     - Particle at 8.0: weight ≈ 0.0001 (extremely low)

2. **Effective Sample Size Check (N_eff):**
   ```
   N_eff = 1 / Σ(weights²)
   ```
   * After outlier: N_eff drops dramatically
   * Most weights become negligible
   * When N_eff < N/2, resampling triggers

3. **Resampling Process (Code lines 222-225):**
   ```
   if N_eff < N / 2:
       indices = np.random.choice(N, size=N, p=weights)
       particles = particles[indices]
       weights = np.ones(N) / N
   ```
   * Selects particles according to their weights
   * High-weight particles (near truth) selected multiple times
   * Low-weight particles (near outlier) eliminated
   * Weights reset to uniform (1/N) for fresh start

4. **Recovery Mechanism:**
   * Step 1: Outlier occurs → weights skewed
   * Step 2: Resampling eliminates bad particles
   * Step 3: Good particles replicated
   * Step 4: New particles distributed around good region
   * Step 5: Next time step, filter continues from recovered state

5. **Visual Evidence:**
   * In outlier_robustness.png, PF (blue) shows:
     - Small bump when outlier hits (temporary effect)
     - Quick recovery back to truth track
     - Maintains accuracy throughout

Conclusion: Resampling acts as a "survival of the fittest" mechanism,
eliminating particles that were corrupted by outliers and preserving
those that remain consistent with the true state, allowing rapid recovery.
```

---

#### **Question 7: Trade-off between robustness and computational cost**

**Reference code:**
- Line 29: `N_PARTICLES = 200`

**Example answer:**
```
Question 7: Robustness vs Computational Cost Trade-off

1. **PF Computational Cost:**
   * Uses 200 particles (N_PARTICLES = 200)
   * Each time step requires:
     - 200 predictions (state transition + noise)
     - 200 likelihood calculations
     - Potential resampling (weighted random sampling)
   * Total: ~200× more computation than EKF/UKF

2. **Comparison:**
   | Filter | Operations/Step | Robustness | Cost |
   |--------|----------------|------------|------|
   | EKF    | ~10-15        | Poor       | Low  |
   | UKF    | ~27           | Poor       | Medium|
   | PF     | ~200+         | Excellent  | High |

3. **When to Use PF Despite Cost:**
   a) **Non-Gaussian Noise:**
      * This assignment: System with outliers
      * PF only filter that handles this correctly
      * EKF/UKF fail → unusable

   b) **Safety-Critical Systems:**
      * When accuracy > speed
      * Acceptable to sacrifice real-time performance
      * Examples: Medical devices, autonomous vehicles

   c) **Offline/Post-Processing:**
      * Computational cost less critical
      * Can take time for accuracy
      * Data analysis, scientific research

   d) **When Computation Available:**
      * Modern GPUs can parallelize particle operations
      * Cloud computing resources available
      * Cost acceptable for better results

4. **When NOT to Use PF:**
   * Real-time systems with strict latency requirements
   * Embedded systems with limited computation
   * When noise is known to be Gaussian (EKF/UKF sufficient)

5. **Quantitative Trade-off:**
   * From results:
     - PF: ~10× slower but X% better accuracy (lower RMSE)
     - Whether worth it depends on application requirements
     - For this scenario (outliers), PF is necessary, not optional

Conclusion: PF trades computational efficiency for robustness. The cost
is justified when dealing with non-Gaussian noise, outliers, or when
maximum accuracy is required and computational resources are available.
```

---

## 📋 Quick Checklist

### Part II (mle_starter.py):
- [ ] Run script: `python3 mle_starter.py`
- [ ] Copy MLE and MAP values from terminal
- [ ] Verify `mle_map_results.png` is saved
- [ ] Answer everything:
  - [ ] Part A: MLE implementation and interpretation
  - [ ] Part B: MAP implementation and comparison with MLE
  - [ ] Part C: Visualization analysis

### Assignment 3 (pf_starter.py):
- [ ] Run script: `python3 pf_starter.py`
- [ ] Copy RMSE values for EKF, UKF, PF
- [ ] Verify `outlier_robustness.png` is saved
- [ ] Answer all questions:
  - [ ] Question 4: Why EKF/UKF fail with outliers
  - [ ] Question 5: Why PF is robust
  - [ ] Question 6: How resampling helps recovery
  - [ ] Question 7: Robustness vs computational cost trade-off

---

## 🎯 Key Concepts Reminder

### Part II (MLE/MAP):
- **MLE:** Data-only estimate, k/n = 15/100 = 0.15
- **MAP:** Prior + data, uses Beta prior, pulls toward 10%
- **Beta Prior:** α=10, β=90, mean = 10/100 = 0.10
- **Posterior:** Combines likelihood and prior, balances both

### Assignment 3 (Robust Tracking):
- **Outliers:** 5% Uniform(0,10) measurements
- **EKF/UKF:** Assume Gaussian → fail with outliers
- **PF:** No assumptions → robust via weight-based filtering
- **Resampling:** Eliminates bad particles, recovers from outliers
- **Trade-off:** PF 200× more computation but handles non-Gaussian

---

Good luck with your submissions! 🚀

