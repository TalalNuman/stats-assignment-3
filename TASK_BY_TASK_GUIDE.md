# Task-by-Task Guide: Part III Coding Assignment

This guide breaks down all 16 tasks/questions individually and explains exactly what needs to be done for each.

---

## ✅ TASKS 1-9: IMPLEMENTATION & PLOTTING TASKS

### **TASK 1: Simulate Ground Truth Trajectory**
**Status:** ✅ Already implemented in code

**What it does:**
- Generates the true position and velocity of a moving object
- Uses a constant velocity model with process noise

**Location in code:** `kf_starter.py`, lines 63-71
```python
def generate_ground_truth(n_steps, dt, F, Q):
```

**What to do:**
- ✅ Nothing! This is already working
- The function creates a trajectory starting at [100, 5, 50, -5] with 100 time steps

**Verification:**
- When you run `kf_starter.py`, it automatically calls this function

---

### **TASK 2: Generate Noisy Radar Measurements path (Including Outliers)**
**Status:** ⚠️ Partially implemented

**What it does:**
- Takes ground truth states
- Converts to radar measurements (range ρ and bearing θ)
- Adds noise to measurements

**Location in code:** `kf_starter.py`, lines 80-88
```python
def generate_measurements(truth_states, R):
```

**Current Status:**
- ✅ Generates noisy measurements (Gaussian noise)
- ❌ Does NOT include outliers in `kf_starter.py`
- ✅ Outliers ARE included in `pf_starter.py` (5% probability)

**What to do:**
- The main assignment uses Gaussian-only noise in `kf_starter.py`
- For outlier robustness testing (Question 13), use `pf_starter.py` which has outliers
- You can mention: "Standard scenario uses Gaussian noise, while outlier scenario (pf_starter.py) includes 5% outliers"

**Note:** The assignment mentions outliers, but the main comparison in `kf_starter.py` uses clean Gaussian noise. Use `pf_starter.py` specifically for outlier robustness analysis.

---

### **TASK 3: Implement Baseline KF (Linearized)**
**Status:** ✅ Already implemented

**What it does:**
- Converts polar measurements (ρ, θ) to Cartesian (x, y) BEFORE filtering
- Then applies standard linear Kalman Filter

**Location in code:** `kf_starter.py`, lines 145-167
```python
def linearized_kf_update(x_priori, P_priori, z_polar, H, R_cart):
```

**What to do:**
- ✅ Already complete!
- Review lines 151-152: Converts `rho, theta` to `z_cartesian`
- Lines 154-166: Standard KF update equations

**How to verify:**
- Look for "Baseline KF" in trajectory plot (blue dashed line)
- Check terminal output: "Baseline KF MSE: X.XXXX"

---

### **TASK 4: Implement EKF**
**Status:** ✅ Already implemented

**What it does:**
- Uses true nonlinear measurement function `h_radar(x)`
- Computes Jacobian of measurement function
- Updates state using linearized version

**Location in code:**
- EKF Update: `kf_starter.py`, lines 169-188
- Jacobian: `kf_starter.py`, lines 93-105

**What to do:**
- ✅ Already complete!
- Review:
  - Line 175: Uses `h_radar(x_priori)` - true nonlinear function
  - Line 179: Computes Jacobian `calculate_jacobian_H(x_priori)`
  - Lines 181-187: Standard update with linearization

**How to verify:**
- Look for "EKF" in trajectory plot (green solid line)
- Check terminal: "EKF MSE: X.XXXX"

---

### **TASK 5: Implement UKF**
**Status:** ✅ Already implemented

**What it does:**
- Generates sigma points around current state estimate
- Propagates sigma points through TRUE nonlinear function `h_radar(x)`
- Recombines to get mean and covariance WITHOUT linearization

**Location in code:**
- UKF Update: `kf_starter.py`, lines 190-234
- Sigma Points: `kf_starter.py`, lines 107-117
 før**: Weights: `kf_starter.py`, lines 119-128

**What to do:**
- ✅ Already complete!
- Key difference from EKF:
  - Lines 196-198: Generates sigma points
  - Lines 201-203: Transforms through `h_func(X[:, i])` - TRUE nonlinear
  - Lines 206-214: Weighted recombination (no Jacobian needed!)

**How to verify:**
- Look for "UKF" in trajectory plot (red dotted line)
- Check terminal: "UKF MSE: X.XXXX"

---

### **TASK 6: Implement Particle Filter (SIR)**
**Status:** ✅ Already implemented

**What it does:**
- Represents belief as weighted particles (500 particles)
- Each particle is a state estimate
- Uses Sequential Importance Resampling (SIR)

**Location in code:** `kf_starter.py`, lines 236-291

**What to do:**
- ✅ Already complete!
- Components:
  - **Prediction** (lines 255-258): Each particle + process noise
  - **Weighting** (lines 260-269): Likelihood based on measurement
  - **Resampling** (lines 281-289): When N_eff < N/2

**Key Features:**
- Line 57: `N_PARTICLES = 500`
- Lines 264-268: Computes likelihood for each particle
- Lines 282-289: Resampling logic (SIR)

**How to verify:**
- Look for "Particle Filter" in trajectory plot (magenta dot-dashed line)
- Check terminal: "Particle Filter MSE: X.XXXX"

---

### **TASK 7: Generate Two Comparison Plots**
**Status:** ✅ Already implemented

**What it does:**
- Creates visualization to compare all filters

**What to do:**
- ✅ Automatically done when you run `kf_starter.py`
- Two plots are saved:
  1. `trajectory_comparison.png`
  2. `position_error.png`

**No additional work needed!**

---

### **TASK 8: Trajectory Plot**
**Status:** ✅ Already created automatically

**What the plot shows:**
- Black solid line: Ground Truth
- Gray dots: Measurements (converted to Cartesian)
- Blue dashed: Baseline KF
- Green solid: EKF
- Red dotted: UKF
- Magenta dot-dashed: Particle Filter

**Location:** Saved as `trajectory_comparison.png` when you run the code

**What to say in report:**
- "Figure 1 (trajectory_comparison.png) shows the trajectory comparison..."
- Compare how close each filter's line is to the black ground truth line

---

### **TASK 9: Position Error Plot**
**Status:** ✅ Already created automatically

**What the plot shows:**
- Error over الثاني for each filter (Euclidean distance from truth)
- Lower = better

**Location:** Saved as `position_error.png` when you run the code

**What to say in report:**
- "Figure 2 (position_error.png) shows the position error over time..."
- Compare error magnitudes and stability of each curve

---

## 📝 TASKS 10-16: ANALYSIS QUESTIONS (Report Writing)

### **QUESTION 10/TASK 11: EKF vs UKF Comparison**

**What to answer:**
- How do EKF and UKF compare in accuracy and stability?
- Which handles the nonlinear measurement model better?

**Data to collect:**
1. **From terminal output:**
   ```
   EKF MSE: X.XXXX
   UKF MSE: X.XXXX
   ```
   → Compare these numbers (lower is better)

2. **From `trajectory_comparison.png`:**
   - Compare green line (EKF) vs red line (UKF)
   - Which stays closer to black ground truth?

3. **From `position_error.png`:**
   - Compare green curve (EKF) vs red curve (UKF)
   - Which has lower error?
   - Which is more stable (smoother curve)?

**How to answer (Structure):**
```
Question 11: EKF vs UKF Comparison

1. Accuracy Comparison:
   - UKF MSE: X.XXXX, EKF MSE: X.XXXX
   - UKF shows X% better accuracy
   - As seen in trajectory_comparison.png, UKF (red) tracks closer to ground truth

2. Stability Comparison:
   - From position_error.png, UKF shows [smoother/more stable] error curve
   - EKF shows [more variation/spikes]

3. Nonlinear Handling:
   - UKF handles nonlinearity better because:
     * It propagates sigma points through TRUE nonlinear function h(x)
     * No linearization approximation
   - EKF uses first-order Taylor expansion (linearization)
     * Less accurate for highly nonlinear systems
     * Jacobian computation can be sensitive

Conclusion: UKF performs better for this nonlinear measurement model.
```

**Key points to mention:**
- UKF doesn't need Jacobian
- UKF captures higher-order moments
- EKF assumes linearity locally

---

### **QUESTION 11/TASK 12: Baseline KF Performance**

**What to answer:**
- How does the baseline KF perform?
- Why does it degrade compared to EKF/UKF?

**Data to collect:**
1. **From terminal:**
   ```
   Baseline KF MSE: X.XXXX
   EKF MSE: X.XXXX
   UKF MSE: X.XXXX
   ```
   → Baseline KF should have HIGHEST MSE

2. **From `trajectory_comparison.png`:**
   - Look at blue dashed line (Baseline KF)
   - How far does it drift from ground truth?

3. **From `position_error.png`:**
   - Blue dashed line = Baseline KF error
   - Compare magnitude to other filters

**How to answer (Structure):**
```
Question 12: Baseline KF Performance

1. Performance Results:
   - Baseline KF MSE: X.XXXX (highest/worst)
   - Compared to EKF (X.XXXX) and UKF (X.XXXX)
   - Shows X% degradation

2. Visual Analysis:
   - In trajectory_comparison.png, Baseline KF (blue dashed) shows 
     significant drift from ground truth (black)
   - Error plot shows consistently higher error magnitudes

3. Why it Degrades:
   - **Information Loss:** Converts polar → cartesian BEFORE filtering
     * Loses original measurement information
     * Conversion itself introduces approximation
   
   - **Linearization Error:** Assumes measurement is linear in cartesian
     * But true measurement is nonlinear (range + bearing)
     * Measurement covariance becomes inaccurate after conversion
   
   - **No Nonlinear Handling:** Unlike EKF/UKF, doesn't account for
     nonlinearity at all, just converts and hopes linear KF works

4. Specific Issues:
   - When target is far from radar, conversion errors compound
   - Bearing measurements near 0° or 180° cause large errors in y-coordinate
   - Covariance R_cartesian is approximate, doesn't match true uncertainty

Conclusion: Baseline KF performs worst because it doesn't properly
handle the nonlinear measurement model.

---

### **QUESTION 12/TASK 13: Particle Filter with Outliers**

**What to answer:**
- How does PF behave with outliers?
- Why is it more robust to non-Gaussian noise?

**Data to collect:**
1. **Run `pf_starter.py`:**
   - This file includes 5% outliers (line 20: `OUTLIER_PROB = 0.05`)
   - Check terminal output for RMSE values

2. **From `outlier_robustness.png`:**
   - Red dots scattered far from truth = outliers
   - Compare how each filter responds to outliers
   - PF (blue) should track better despite outliers

3. **Compare with standard scenario:**
   - Also check PF performance in `kf_starter.py` (no outliers)
   - PF should handle outliers better than EKF/UKF

**How to answer (Structure):**
```
Question 13: Particle Filter Robustness to Outliers

1. Behavior with Outliers:
   - From outlier_robustness.png, when outliers occur (red dots):
     * PF (blue line) maintains tracking closer to truth
     * EKF/UKF show larger deviations when outliers hit
   
   - RMSE from pf_starter.py:
     * PF RMSE: X.XXX
     * EKF RMSE: X.XXX (higher)
     * UKF RMSE: X.XXX (higher)

2. Why PF is More Robust:

   a) **No Gaussian Assumption:**
      * EKF/UKF assume measurement noise is Gaussian
      * Outliers violate this assumption → filters trust bad measurements
      * PF makes no distributional assumption → naturally down-weights outliers

   b) **Weight-Based Filtering:**
      * When outlier occurs, particles far from measurement get LOW weights
      * Only particles consistent with true state keep high weights
      * Outliers don't corrupt the entire estimate

   c) **Full Distribution Representation:**
      * PF represents full posterior distribution (not just mean + covariance)
      * Can represent multi-modal distributions
      * Outliers create temporary mode that gets filtered out

   d) **Resampling Removes Bad Particles:**
      * After weighting, low-weight particles are eliminated
      * Only good particles are resampled
      * Outliers get naturally filtered through this process

3. Comparison:
   - EKF/UKF: Assume Gaussian → outliers treated as valid measurements
   - PF: No assumption → outliers get low likelihood → filtered out

Conclusion: PF is robust because it doesn't assume Gaussian noise and
uses weight-based filtering that naturally handles outliers.
```

**Key points:**
- No Gaussian assumption
- Weighted representation
- Resampling filters bad particles

---

### **QUESTION 13/TASK 14: Computational Trade-offs**

**What to answer:**
- Why is PF more expensive?
- When might you prefer it despite the cost?

**Data to collect:**
1. **From code:**
   - Line 57 in `kf_starter.py`: `N_PARTICLES = 500`
   - This means 500 particles evaluated EVERY time step

2. **Count operations:**
   - EKF: ~10-20 matrix operations per step (small matrices)
   - UKF: ~27 sigma points (2n+1 for n=4 state), each transformed
   - PF: 500 particles, each needs prediction + likelihood calculation

**How to answer (Structure):**
```
Question 14: Computational Trade-offs

1. Why PF is More Expensive:

   a) **Particle Evaluations:**
      * PF uses 500 particles (N_PARTICLES = 500)
      * Each particle requires:
        - Prediction step: State transition + noise sample
        - Likelihood calculation: Compute p(z|x) for each particle
        - Matrix operations for each particle
      * Total: 500× operations per time step

   b) **Resampling Cost:**
      * Additional computation when N_eff < N/2
      * Random sampling from weighted distribution
      * Memory operations for particle duplication

   c) **Memory Requirements:**
      * Must store 500 state vectors (vs 1 for EKF/UKF)
      * Must store weights for all particles
      * Higher memory footprint

   d) **Comparison:**
      * EKF: ~O(n³) operations (n=4 state dimension)
      * UKF: ~O(27) = 27 function evaluations
      * PF: ~O(500) = 500 function evaluations + resampling

2. Computational Complexity:
   - EKF: Fast, suitable for real-time applications
   - UKF: Moderate, slightly slower than EKF
   - PF: Slow, may not meet real-time requirements for large N

3. When to Prefer PF Despite Cost:

   a) **Non-Gaussian Distributions:**
      * When noise/distributions are clearly non-Gaussian
      * EKF/UKF assume Gaussian → inaccurate
      * PF handles any distribution

   b) **Highly Nonlinear Systems:**
      * When nonlinearities are severe
      * UKF may fail, EKF definitely fails
      * PF doesn't linearize → can handle any nonlinearity

   c) **Multi-modal Distributions:**
      * When posterior has multiple peaks
      * EKF/UKF assume single peak (unimodal)
      * PF can represent multiple modes

   d) **Critical Applications:**
      * When accuracy > speed
      * When computational resources available
      * Safety-critical systems

   e) **Complex Sensor Models:**
      * When measurement model is complex/black-box
      * EKF needs Jacobian (may be unavailable/hard)
      * UKF needs function evaluation (must be available)
      * PF only needs likelihood function

4. Trade-off Summary:
   | Filter | Speed | Accuracy | Non-Gaussian | Nonlinear |
   |--------|-------|----------|--------------|-----------|
   | EKF    | Fast  | Good     | Poor         | Moderate  |
   | UKF    | Medium| Better   | Poor         | Good      |
   | PF     | Slow  | Best     | Excellent    | Excellent |

Conclusion: PF is expensive due to particle sampling, but necessary
when dealing with non-Gaussian noise, severe nonlinearities, or when
maximum accuracy is required.
```

**Key points:**
- 500 particles = 500× more computation
- Use PF when: non-Gaussian, highly nonlinear, multi-modal, critical accuracy

---

### **QUESTION 14/TASK 15: UKF Parameter α (Alpha)**

**What to answer:**
- What is the role of tuning parameter α?
- What happens if it is too small?

**Data to collect:**
1. **From code:**
   - Line 52: `ALPHA = 0.1`
   - This parameter controls sigma point spread

2. **To experiment (optional):**
   - Try changing ALPHA to 0.01 (very small) and re-run
   - Try ALPHA = 1.0 (larger) and compare results

**How to answer (Structure):**
```
Question 15: UKF Parameter α (Alpha)

1. Role of α Parameter:

   α controls the **spread of sigma points** around the mean.

   In UKF algorithm:
   - Sigma points are generated: x ± sqrt((n+λ)P)
   - Where λ = α²(n+κ) - n
   - Larger α → larger λ → sigma points spread farther
   - Smaller α → smaller λ → sigma points cluster closer

   **Current value:** α = 0.1 (line 52 of code)

2. Mathematical Role:

   - α typically chosen in range [10⁻³, 1]
   - α = 0.1 means sigma points spread moderately from mean
   - Controls how much of state uncertainty is explored

3. If α is Too Small (e.g., α = 0.01):

   a) **Insufficient Exploration:**
      * Sigma points very close to mean
      * May miss important regions of distribution
      * Underestimates uncertainty

   b) **Numerical Instability:**
      * Very small spread can cause:
        - Near-singular covariance matrices
        - Poor numerical conditioning
        - Division by small numbers

   c) **Linearization-like Behavior:**
      * If sigma points too close → acts like EKF
      * Loses advantage of sigma point method
      * Fails to capture nonlinearity

   d) **Poor Accuracy:**
      * Doesn't explore state space enough
      * May diverge or lose tracking
      * Especially problematic in high uncertainty regions

4. If α is Too Large (e.g., α = 2.0):

   a) **Over-exploration:**
      * Sigma points very far from mean
      * Includes irrelevant regions
      * Overestimates uncertainty

   b) **Wasteful Computation:**
      * Explores regions with low probability
      * Reduces efficiency

5. Optimal Choice:

   - α = 0.1 is good default (used in code)
   - Balances exploration vs accuracy
   - Standard choice in literature
   - Works well for most applications

Conclusion: α controls sigma point spread. Too small → insufficient
exploration, poor nonlinearity capture. Optimal α ~ 0.1 for most cases.
```

**Key points:**
- Controls spread of sigma points
- Too small → like EKF, numerical issues
- Too large → over-exploration, waste

---

### **QUESTION 15/TASK 16: Weight Degeneracy & Resampling**

**What to answer:**
- What is weight degeneracy?
- How does resampling mitigate it?
- What is sample impoverishment?

**Data to collect:**
1. **From code:**
   - Lines 282-289: Resampling logic
   - Line 283: `N_eff = 1.0 / np.sum(weights ** 2)`
   - Line 285: Resampling threshold: `N_PARTICLES / 2.0`

**How to answer (Structure):**
```
Question 16: Weight Degeneracy & Resampling

1. What is Weight Degeneracy?

   Weight degeneracy occurs when most particles have very low weights,
   and only a few particles have significant weights.

   **Problem:**
   - After several time steps, most particles become unlikely
   - Only 1-2 particles have high weights
   - Effective sample size becomes very small
   - Most computation is wasted on irrelevant particles

   **Mathematical Measure:**
   - Effective sample size: N_eff = 1 / Σ(weights²)
   - If N_eff << N → degeneracy
   - Perfect weights: N_eff = N (all equal)
   - Degenerate: N_eff ≈ 1 (one particle dominates)

   **Why it Happens:**
   - Particle with measurement-consistent state gets high weight
   - Particles far from measurement get exponentially low weights
   - After normalization, most weights become negligible
   - Repeats every time step → degeneracy worsens

2. How Resampling Mitigates Degeneracy:

   **Resampling Process (Code lines 285-289):**

   a) **Check Condition:**
      ```
      if N_eff < N_PARTICLES / 2:
      ```
      * When effective samples drop below 50% of total
      * Triggers resampling

   b) **Sample New Particles:**
      ```
      indices = np.random.choice(N, size=N, p=weights)
      ```
      * Randomly selects particles according to their weights
      * High-weight particles likely to be selected (possibly multiple times)
      * Low-weight particles rarely/never selected

   c) **Reset Weights:**
      ```
      weights = np.ones(N) / N
      ```
      * All particles get equal weight (1/N)
      * Fresh start for next iteration

   **Benefits:**
   - Eliminates useless low-weight particles
   - Focuses computation on relevant particles
   - Maintains diversity (at least temporarily)
   - Prevents computation waste

   **Analogy:**
   - Like natural selection: only "fit" particles survive
   - Replicates good particles to maintain sample size
   - Removes "unfit" particles

3. What is Sample Impoverishment?

   **Definition:**
   Sample impoverishment occurs AFTER resampling when many particles
   become identical copies of the same high-weight particle.

   **Problem:**
   - Resampling duplicates high-weight particles
   - May get 10-50 copies of same particle
   - Reduces diversity in state space
   - All duplicates explore same region

   **Consequences:**
   - Reduced ability to recover from errors
   - If best particle is wrong → many wrong particles
   - Loss of exploration capability
   - May get "stuck" in local region

   **Trade-off:**
   - Resampling prevents degeneracy (good)
   - But causes sample impoverishment (bad)
   - Need to balance: resample when necessary, but accept diversity loss

4. Code Implementation:

   **Effective Sample Calculation (line 283):**
   ```python
   N_eff = 1.0 / np.sum(weights ** 2)
   ```
   - Calculates how many "effective" particles exist
   - If weights = [1/N, 1/N, ..., 1/N] → N_eff = N (perfect)
   - If weights = [0.99, 0.01/N, ...] → N_eff ≈ 1 (degenerate)

   **Resampling Trigger (line 285):**
   ```python
   if N_eff < N_PARTICLES / 2.0:
   ```
   - Threshold: when < 50% effective samples
   - Prevents severe degeneracy
   - Standard SIR (Sequential Importance Resampling) approach

5. Mitigation Strategies:

   **Beyond Basic Resampling:**
   - Regularization: Add small noise to resampled particles
   - Stratified resampling: More systematic than random choice
   - Increased particle count: More particles = less impoverishment
   - Better proposal distribution: Reduces weight variance

Conclusion: Weight degeneracy is the concentration of weights on few
particles. Resampling eliminates low-weight particles but causes sample
impoverishment (duplication). This is a fundamental trade-off in PF.
```

**Key points:**
- Degeneracy: most weights → 0, few particles dominate
- Resampling: eliminate bad, duplicate good
- Impoverishment: too many copies, loss of diversity
- Trade-off: necessary evil

---

## 📋 SUMMARY CHECKLIST

### Implementation Tasks (1-9):
- [ ] Task 1: ✅ Automatic (generate_ground_truth)
- [ ] Task 2: ✅ Automatic (generate_measurements) + use pf_starter.py for outliers
- [ ] Task 3: ✅ Complete (linearized_kf_update)
- [ ] Task 4: ✅ Complete (ekf_update)
- [ ] Task 5: ✅ Complete (ukf_update)
- [ ] Task 6: ✅ Complete (particle_filter_step)
- [ ] Task 7: ✅ Automatic (plots saved)
- [ ] Task 8: ✅ Automatic (trajectory_comparison.png)
- [ ] Task 9: ✅ Automatic (position_error.png)

### Analysis Questions (10-16):
- [ ] Question 11: Compare EKF vs UKF (accuracy, stability, nonlinear handling)
- [ ] Question 12: Analyze Baseline KF (performance, why it degrades)
- [ ] Question 13: PF with outliers (behavior, robustness explanation)
- [ ] Question 14: Computational trade-offs (why expensive, when to use)
- [ ] Question 15: UKF α parameter (role, what if too small)
- [ ] Question 16: Weight degeneracy (definition, resampling, impoverishment)

---

## 🎯 FINAL STEPS

1. **Run scripts:**
   ```bash
   python3 kf_starter.py
   python3 pf_starter.py
   ```

2. **Collect outputs:**
   - Copy MSE/RMSE values from terminal
   - Verify graphs are saved (3 PNG files)

3. **Write report:**
   - Use the structure provided for each question
   - Include graphs with captions
   - Reference specific code lines where relevant
   - Support answers with numerical results

4. **Submit:**
   - Code files
   - Generated graphs
   - Written report with all questions answered

---

Good luck! 🚀
