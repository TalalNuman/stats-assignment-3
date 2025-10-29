# Instructions for Coding Assignment - Part III

## 📋 Overview
This assignment requires you to run three Python scripts that implement and compare different filtering techniques for radar tracking. You'll analyze the results and answer questions based on the generated plots and numerical outputs.

---

## 🛠️ Setup Instructions

### Step 1: Install Required Packages
Open your terminal/command prompt and run:
```bash
pip3 install numpy matplotlib scipy
```
Or if you're using `pip`:
```bash
pip install numpy matplotlib scipy
```

### Step 2: Download/Get the Files
Make sure you have these three files in the same folder:
- `kf_starter.py` - Main assignment file (EKF, UKF, PF, Baseline KF)
- `pf_starter.py` - Additional file for outlier robustness testing
- `mle_starter.py` - Part II assignment (if needed)

---

## 📊 Running the Scripts

### File 1: `kf_starter.py` (Main Assignment)
**This is the PRIMARY file for your assignment questions.**

Run it with:
```bash
python3 kf_starter.py
```
or
```bash
python kf_starter.py
```

**What it does:**
- Implements 4 filters: Baseline KF, EKF, UKF, and Particle Filter
- Generates radar tracking simulation
- Creates 2 plots (automatically saved as PNG files)
- Prints MSE (Mean Squared Error) comparison in terminal

**Outputs you'll see:**
1. **Terminal output:**
   ```
   === Final Mean Squared Error (MSE) Comparison ===
   Baseline KF MSE: X.XXXX
   EKF MSE:          X.XXXX
   UKF MSE:          X.XXXX
   Particle Filter MSE: X.XXXX
   ```
   
2. **Saved plots:**
   - `trajectory_comparison.png` - Shows all filter trajectories vs ground truth
   - `position_error.png` - Shows error over time for each filter

### File 2: `pf_starter.py` (Optional - for Question 3)
**Use this for analyzing outlier robustness (Question 3).**

Run it with:
```bash
python3 pf_starter.py
```

**What it does:**
- Tests EKF, UKF, and PF with 5% outliers in measurements
- Shows how each filter handles non-Gaussian noise
- Generates 1 plot and prints RMSE values

**Outputs:**
- Terminal: RMSE values for EKF, UKF, and PF
- Saved plot: `outlier_robustness.png`

### File 3: `mle_starter.py` (Part II - Separate Assignment)
Run if needed for Part II:
```bash
python3 mle_starter.py
```

---

## 📝 Answering Assignment Questions

### **Question 1: EKF vs UKF Comparison**
**What to analyze:**
- Compare the MSE values for EKF vs UKF from terminal output
- Look at the trajectory plot (`trajectory_comparison.png`):
  - Which filter (green=EKF, red=UKF) stays closer to black ground truth line?
- Look at the error plot (`position_error.png`):
  - Which has lower error over time?
  - Which is more stable (smoother error curve)?

**Graph needed:** Use `trajectory_comparison.png` and `position_error.png`

**Answer should include:**
- Numerical comparison (MSE values)
- Visual analysis (which looks better on plots)
- Explanation: UKF handles nonlinearities better because it propagates sigma points through the true nonlinear function, while EKF linearizes (first-order approximation)

---

### **Question 2: Baseline KF Performance**
**What to analyze:**
- Look at MSE for Baseline KF vs EKF/UKF in terminal
- In trajectory plot: Baseline KF is blue dashed line (`b--`)
- Compare how far it drifts from ground truth

**Graph needed:** Use `trajectory_comparison.png` and `position_error.png`

**Answer should include:**
- Baseline KF has HIGHER MSE (worse performance)
- Why it degrades: 
  - Converts polar to cartesian BEFORE filtering (loss of information)
  - Doesn't account for nonlinearity of measurement model
  - Assumes linear measurement relationship

---

### **Question 3: Particle Filter with Outliers**
**Two parts:**
- Part A: Run `kf_starter.py` - see PF performance in standard scenario
- Part B: Run `pf_starter.py` - see PF with 5% outliers

**Graph needed:** 
- From `kf_starter.py`: `trajectory_comparison.png` and `position_error.png`
- From `pf_starter.py`: `outlier_robustness.png`

**What to analyze:**
- In `outlier_robustness.png`, red dots are outliers (measurements far from truth)
- PF (blue line) should track better than EKF/UKF when outliers occur
- Check RMSE values in terminal

**Answer should include:**
- PF is more robust because:
  - It represents full probability distribution (not Gaussian approximation)
  - Outliers get low weights, don't corrupt entire estimate
  - EKF/UKF assume Gaussian noise, outliers violate this assumption

---

### **Question 4: Computational Trade-offs**
**No graph needed** - This is analytical.

**Answer should include:**
- Why PF is expensive:
  - Computes likelihood for N particles (500 in code) each time step
  - Resampling adds computational cost
  - More memory (storing all particles)
- When to use PF despite cost:
  - Non-Gaussian noise/distributions
  - Highly nonlinear systems
  - Multi-modal distributions
  - When accuracy is critical and computation available

**Check the code:**
- Line 57 in `kf_starter.py`: `N_PARTICLES = 500`
- This means 500 particles evaluated per time step!

---

### **Question 5: UKF Parameter α (Alpha)**
**Graph needed:** You'll need to modify code (see below) or explain theoretically.

**To experiment:**
1. Open `kf_starter.py`
2. Find line 52: `ALPHA = 0.1`
3. Try changing to: `ALPHA = 0.01` (very small) and `ALPHA = 1.0` (large)
4. Re-run and compare results

**Answer should include:**
- **Role of α:** Controls spread of sigma points (how far from mean)
- **If too small:**
  - Sigma points too close together
  - May miss important regions of distribution
  - Can cause numerical instability
  - May not capture nonlinearity well
- **If too large:**
  - Sigma points too far apart
  - May include irrelevant regions
  - Over-estimate uncertainty

**Current value:** α = 0.1 (line 52) - this is a reasonable choice

---

### **Question 6: PF Weight Degeneracy & Resampling**
**No graph needed** - But you can verify in code.

**Concepts to explain:**

**Weight Degeneracy:**
- After a few time steps, most particles get very low weights
- Only a few particles have significant weight
- Effective sample size becomes very small
- **Check code:** Lines 282-283 in `kf_starter.py` calculate `N_eff = 1 / sum(weights²)`

**How Resampling Mitigates:**
- Lines 285-289 in `kf_starter.py`:
  - If `N_eff < N_PARTICLES / 2` (threshold), resample
  - Select particles according to their weights
  - Reset all weights to uniform (1/N)
  - This removes low-weight particles and duplicates high-weight ones

**Sample Impoverishment:**
- After resampling, diversity decreases
- Multiple copies of same high-weight particle
- Reduces exploration of state space
- Trade-off: prevents degeneracy but reduces diversity

**Answer should include:**
- Definition of weight degeneracy
- How resampling helps (distributes particles according to posterior)
- What sample impoverishment is
- The trade-off between preventing degeneracy and maintaining diversity

---

## 📸 Graph Locations

After running the scripts, graphs are automatically saved as:

### From `kf_starter.py`:
1. **`trajectory_comparison.png`**
   - **Use for:** Questions 1, 2, 3
   - Shows: Ground truth (black), measurements (gray dots), and all 4 filters
   
2. **`position_error.png`**
   - **Use for:** Questions 1, 2
   - Shows: Error over time for each filter

### From `pf_starter.py`:
3. **`outlier_robustness.png`**
   - **Use for:** Question 3
   - Shows: Truth, measurements (with outliers in red), and filter estimates

---

## ✅ Checklist Before Submission

- [ ] Run `kf_starter.py` successfully
- [ ] Check terminal output for MSE values (copy these!)
- [ ] Verify graphs are saved: `trajectory_comparison.png` and `position_error.png`
- [ ] Run `pf_starter.py` for outlier analysis (Question 3)
- [ ] Verify `outlier_robustness.png` is saved
- [ ] Answer all 6 questions with:
  - Numerical results where relevant
  - Graph references ("As shown in Figure X...")
  - Theoretical explanations
- [ ] Include graphs in your report/document

---

## 🆘 Troubleshooting

**Error: "ModuleNotFoundError: No module named 'scipy'"**
- Solution: Run `pip3 install scipy numpy matplotlib`

**Graphs don't show up:**
- Check if PNG files are created in the same folder as the scripts
- If not, the code will save them automatically (modified version)

**Results are different each run:**
- This is NORMAL! The simulation uses random noise
- For consistent results, you can add `np.random.seed(42)` at the top of `__main__` block

**Python version issues:**
- Make sure you're using Python 3.6 or higher
- Check with: `python3 --version`

---

## 📚 Key Concepts Reminder

- **Baseline KF:** Linearizes by converting polar→cartesian first
- **EKF:** Linearizes the nonlinear measurement function (1st order Taylor)
- **UKF:** Propagates sigma points through true nonlinear function
- **PF:** Uses weighted particles to represent distribution (no Gaussian assumption)

---

Good luck! 🎓

