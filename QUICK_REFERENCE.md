# Quick Reference: Graphs for Each Question

## 📊 Graph to Question Mapping

### **Question 1: EKF vs UKF Comparison**
**Graphs needed:**
- ✅ `trajectory_comparison.png` - Compare green (EKF) and red (UKF) lines vs black (truth)
- ✅ `position_error.png` - Compare error curves (green=EKF, red=UKF)

**What to write:**
- "As shown in trajectory_comparison.png, the UKF (red line) tracks closer to the ground truth..."
- "The position_error.png shows that UKF maintains lower error..."

---

### **Question 2: Baseline KF Performance**
**Graphs needed:**
- ✅ `trajectory_comparison.png` - Look at blue dashed line (Baseline KF)
- ✅ `position_error.png` - Blue dashed line shows Baseline KF error

**What to write:**
- "In trajectory_comparison.png, the Baseline KF (blue dashed) drifts significantly from ground truth..."
.accounting_ops

---

### **Question 3: Particle Filter with Outliers**
**Graphs needed:**
- ✅ `trajectory_comparison.png` - Look at magenta/dotted line (PF)
- ✅ `outlier_robustness.png` - Compare all filters with outliers (red dots)

**What to write:**
- "Figure X (outlier_robustness.png) shows the PF (blue) maintains tracking even when outliers occur (red dots)..."
- "Despite outliers at time steps X, Y, Z, the PF shows less deviation than EKF/UKF..."

---

### **Question 4: Computational Trade-offs**
**Graph needed:**
- ❌ No graph - Analytical question

**What to write:**
- Reference code: N_PARTICLES = 500 means 500 likelihood calculations per step
- Compare: EKF (~10 matrix operations) vs PF (500+ calculations)

---

### **Question 5: UKF Parameter α (Alpha)**
**Graph needed:**
- ⚠️ Optional - Can modify ALPHA in code and re-run to compare

**What to write:**
- Theoretical explanation of sigma point spread
- Can mention: "To verify, I modified ALPHA from 0.1 to 0.01 and observed..."

---

### **Question 6: Weight Degeneracy & Resampling**
**Graph needed:**
- ❌ No graph - But can reference code lines

**What to write:**
- Explain concept with reference to code: "The resampling condition at line 285..."
- Reference N_eff calculation at line 283

---

## 📁 Files You'll Generate

After running scripts, you'll have:

1. **`trajectory_comparison.png`** ← Main graph for Q1, Q2, Q3
2. **`position_error.png`** ← Main graph for Q1, Q2  
3. **`outlier_robustness.png`** ← For Q3
4. **`mle_map_results.png`** ← For Part II (if needed autonomously)

---

## 💻 Terminal Output to Copy

### From `kf_starter.py`:
```
=== Final Mean Squared Error (MSE) Comparison ===
Baseline KF MSE: X.XXXX
EKF MSE:          X.XXXX
UKF MSE:          X.XXXX
Particle Filter MSE: X.XXXX
```
**→ Copy these numbers for your report!**

### From `pf_starter.py`:
```
EKF RMSE: X.XXX
UKF RMSE: X.XXX
PF RMSE:  X.XXX
```
**→ Use these for Question 3 (outlier robustness)**

---

## ✍️ Suggested Answer Format

For each question, include:

1. **Numerical results** (MSE/RMSE from terminal)
2. **Graph reference** ("As shown in Figure X...")
3. **Visual observation** (what you see in the plot)
4. **Theoretical explanation** (why it happens)

Example:
> **Question 1 Response:**
> The MSE values show UKF (X.XX) performs better than EKF (X.XX). 
> As shown in trajectory_comparison.png (Figure 1), the UKF estimate (red) 
> closely follows the ground truth (black), while EKF (green) shows more deviation. 
> This occurs because UKF propagates sigma points through the true nonlinear 
> measurement function, whereas EKF relies on a first-order linearization...

---

## ⚡ One-Line Summary

- **Q1-Q2:** Use `trajectory_comparison.png` + `position_error.png`
- **Q3:** Use `outlier_robustness.png` + `trajectory_comparison.png`
- **Q4:** No graph needed - reference code N_PARTICLES = 500
- **Q5:** No graph required (optional experiment with ALPHA)
- **Q6:** No graph needed - reference code lines 282-289

