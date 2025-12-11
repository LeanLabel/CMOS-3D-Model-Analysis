# CMOS 3D Model Analysis

30.202 : Design of Intelligent Digital Integrated Circuits and Systems - 2D-2 Project

## Overview

This project analyses survey data comparing 2D vs 3D model comprehension for CMOS SRAM layouts. The study investigates whether a tangible 3D printed model can improve comprehension of CMOS SRAM layouts compared to traditional 2D representations.

## Results & Analysis

The survey was completed by 20 respondents.

### Participant Demographics

![Understanding Levels](figures/understanding\_levels.png)

*90% of respondents were beginners in CMOS technology*

![Respondent Roles](figures/respondent\_roles.png)

*80% of participants were undergraduate students*

### Performance Improvement

![Before vs After Comparison](figures/before\_vs\_after.png)

*Significant improvement across all question types after 3D model interaction*

### Hypothesis Testing

A statistical analysis was performed using a one-sample t-test to validate the model's effectiveness:  
**Null hypothesis H₀**: Mean correct responses = 15 (no significant improvement)  
**Alternative hypothesis H₁**: Mean correct responses > 15 (significant improvement)  

**Results:**  
Sample mean = 18.3, SD = 1.63, n = 20  
Critical t-value = 2.539 (α = 0.01, df = 19)  
t(n-1) = 9.13, p < 0.01  

**Conclusion:**  
Reject H₀ at α = 0.01. The 3D model produces a statistically significant.

### Statistical Analysis

| Metric | Value |
| -------- | ------- |
| Total Respondents | 20 |
| Average Correct (Before) | 9.3/20 |
| Average Correct (After) | 18.3/20 |
| Improvement | 96.8% |
| Critical t-value | 2.539 |
| Confidence Level | 99% |
| Result | Significant Improvement |

## Conclusion

The 3D model significantly enhanced understanding of CMOS SRAM layouts, particularly for spatial relationships (p < 0.01).

