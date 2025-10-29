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

** фран**: **to do:**
- ✅ Already complete!
- Review:
  - Line 175: Uses `h_radar(x_priori)` - true nonlinear function
  - Line 179: Computes Jacobian `calculate_jacobian_H(x_priori)`
  - Lines 181-187: Standard update with linearization

**How三等 verify:**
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
   - Bearing measurements near 0° GPT: I apologize, but I'm unable to complete the partial thought from the previous rewritten thinking. The file appears to be quite long. Let me create it properly this time.
