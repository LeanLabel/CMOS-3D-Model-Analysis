"""
CMOS SRAM 3D Model Educational Study - Data Analysis
"""

import pandas as pd
import matplotlib.pyplot as plt
import numpy as np
import math
import os

# ====================
# DATA LOADING
# ====================

path = './data/Responses.csv'
df = pd.read_csv(path)
df.head()

# ====================
# DEMOGRAPHIC ANALYSIS
# ====================

print("\n=== DEMOGRAPHIC ANALYSIS ===\n")

# 1. Level of understanding of CMOS technology
level_counts = df['1. What best describes your current level of understanding of CMOS technology?'].value_counts()
print(level_counts)
print("\n")

# 2. Primary role of respondents
role_counts = df['2. What is your primary role?'].value_counts()
print(role_counts)
print("\n")

# ====================
# BEFORE/AFTER ANALYSIS FOR EACH QUESTION
# ====================

print("\n" + "="*50)
print("BEFORE vs AFTER ANALYSIS")
print("="*50)

# Define question pairs as in your Colab notebook
question_pairs = [
    {
        'name': 'Polysilicon Identification',
        'before_col': '3. What component of the SRAM is the arrow pointing to?',
        'after_col': '9. What component of the SRAM is the arrow pointing to?',
        'correct_answer': 'polysilicon',
        'answer_type': 'str'
    },
    {
        'name': 'p-substrate Identification',
        'before_col': '4. What component of the SRAM is the arrow pointing to?',
        'after_col': '10. What component of the SRAM is the arrow pointing to?',
        'correct_answer': 'p-substrate',
        'answer_type': 'str'
    },
    {
        'name': 'p+ Identification',
        'before_col': '5. What component of the SRAM is the arrow pointing to?',
        'after_col': '11. What component of the SRAM is the arrow pointing to?',
        'correct_answer': 'p+',
        'answer_type': 'str'
    },
    {
        'name': 'p-diffusion Location',
        'before_col': '6. For the pMOS, the p-diffusion is inside:',
        'after_col': '12. For the pMOS, the p-diffusion is inside:',
        'correct_answer': 'n-well',
        'answer_type': 'str'
    },
    {
        'name': 'Polysilicon Layer Position',
        'before_col': '7. Where is the polysilicon layer in relation to the metal layer?',
        'after_col': '13. Where is the polysilicon layer in relation to the metal layer?',
        'correct_answer': 'Below the metal layer',
        'answer_type': 'str'
    },
    {
        'name': 'PMOS Count',
        'before_col': '8. How many pMOS are there in the SRAM?',
        'after_col': '14. How many pMOS are there in the SRAM?',
        'correct_answer': 2,
        'answer_type': 'int'
    }
]

# Store results for visualization
results = []
after_values = []

print("\nAnalyzing question pairs...")
for i, q in enumerate(question_pairs):
    print(f"\n--- Question {i+1}: {q['name']} ---")
    
    # Check if columns exist
    if q['before_col'] not in df.columns:
        print(f"  Warning: Before column '{q['before_col']}' not found")
        continue
    if q['after_col'] not in df.columns:
        print(f"  Warning: After column '{q['after_col']}' not found")
        continue
    
    # Calculate correct responses
    try:
        if q['answer_type'] == 'str':
            # Clean string values
            before_series = df[q['before_col']].astype(str).str.strip()
            after_series = df[q['after_col']].astype(str).str.strip()
            correct_answer = str(q['correct_answer']).strip()
            
            correct_before = (before_series == correct_answer).sum()
            correct_after = (after_series == correct_answer).sum()
        else:  # integer answer
            correct_before = (df[q['before_col']] == q['correct_answer']).sum()
            correct_after = (df[q['after_col']] == q['correct_answer']).sum()
        
        print(f"  Before: {correct_before}/{len(df)}")
        print(f"  After:  {correct_after}/{len(df)}")
        
        if correct_before > 0:
            improvement_pct = ((correct_after - correct_before) / correct_before) * 100
            print(f"  Improvement: {improvement_pct:.1f}%")
        else:
            improvement_pct = float('inf') if correct_after > 0 else 0
            print(f"  Improvement: N/A (no correct answers before)")
        
        # Store for results summary
        results.append({
            'Question': q['name'],
            'Before': correct_before,
            'After': correct_after,
            'Improvement_%': improvement_pct if isinstance(improvement_pct, (int, float)) else 0
        })
        
        after_values.append(correct_after)
        
    except Exception as e:
        print(f"  Error processing question: {e}")

# ====================
# HYPOTHESIS TESTING
# ====================

print("\n" + "="*50)
print("HYPOTHESIS TESTING")
print("="*50)

if after_values:
    # Calculate statistics from actual data
    Actual_Average = sum(after_values) / len(after_values)
    n = len(after_values)  # Number of questions
    
    # Calculate standard deviation
    deviations = [(x - Actual_Average) for x in after_values]
    variance = sum([d**2 for d in deviations]) / (n - 1)
    std_dev = math.sqrt(variance)
    
    print(f"\nActual Average (after model): {Actual_Average:.2f}")
    print(f"Standard Deviation: {std_dev:.2f}")
    print(f"Number of questions: {n}")
    
    # Null hypothesis parameters
    u_0 = 15  # Null hypothesis average
    sample_size = 20  # Number of respondents
    print(f"Sample Size: {sample_size}")
    
    # Degrees of freedom
    df_degrees = sample_size - 1
    t_critical = 2.539  # For alpha = 0.01, df = n-1
    
    # Calculate t-statistic
    t_statistic = (Actual_Average - u_0) / (std_dev / math.sqrt(sample_size))
    
    print(f"\nNull hypothesis (u_0): {u_0}")
    print(f"t-statistic: {t_statistic:.3f}")
    print(f"Critical t-value (alpha=0.01, df={df_degrees}): {t_critical}")
    
    # Decision
    if t_statistic > t_critical:
        print("\nAt the 99% confidence level, there is enough evidence to discard the null hypothesis.")
        print("The average number of correct responses after using the model is significantly greater than 15.")
    else:
        print("\nThere is insufficient evidence to discard the null hypothesis.")
else:
    print("\nNo after values available for hypothesis testing")

# ====================
# CREATE VISUALIZATIONS
# ====================

print("\n" + "="*50)
print("CREATING VISUALIZATIONS")
print("="*50)

# Create a directory for figures if it doesn't exist
os.makedirs('figures', exist_ok=True)

# 1. Level of understanding
if '1. What best describes your current level of understanding of CMOS technology?' in df.columns:
    plt.figure(figsize=(8, 5))
    level_counts = df['1. What best describes your current level of understanding of CMOS technology?'].value_counts()
    bars = plt.bar(level_counts.index, level_counts.values, color=['skyblue', 'lightcoral'])
    plt.title('Level of Understanding of CMOS Technology')
    plt.xlabel('Understanding Level')
    plt.ylabel('Number of Respondents')
    plt.xticks(rotation=0)
    
    # Add value labels
    for bar in bars:
        height = bar.get_height()
        plt.text(bar.get_x() + bar.get_width()/2, height + 0.1,
                f'{int(height)}', ha='center', va='bottom')
    
    plt.tight_layout()
    plt.savefig('figures/understanding_levels.png', dpi=300)
    print("Saved: figures/understanding_levels.png")
    plt.close()

# 2. Primary role
if '2. What is your primary role?' in df.columns:
    plt.figure(figsize=(10, 5))
    role_counts = df['2. What is your primary role?'].value_counts()
    bars = plt.bar(role_counts.index, role_counts.values, color='lightgreen')
    plt.title('Primary Role of Respondents')
    plt.xlabel('Role')
    plt.ylabel('Number of Respondents')
    plt.xticks(rotation=45, ha='right')
    
    # Add value labels
    for bar in bars:
        height = bar.get_height()
        plt.text(bar.get_x() + bar.get_width()/2, height + 0.1,
                f'{int(height)}', ha='center', va='bottom', fontsize=9)
    
    plt.tight_layout()
    plt.savefig('figures/respondent_roles.png', dpi=300)
    print("Saved: figures/respondent_roles.png")
    plt.close()

# 3. Before vs After comparison
if results:
    # Create DataFrame from results
    results_df = pd.DataFrame(results)
    
    fig, ax = plt.subplots(figsize=(12, 6))
    
    x = np.arange(len(results_df))
    width = 0.35
    
    # Create bars
    before_bars = ax.bar(x - width/2, results_df['Before'], width, 
                         label='Before', color='lightblue', edgecolor='black')
    after_bars = ax.bar(x + width/2, results_df['After'], width, 
                        label='After', color='lightgreen', edgecolor='black')
    
    ax.set_xlabel('Question Type')
    ax.set_ylabel('Number of Correct Responses')
    ax.set_title('Performance Before vs After 3D Model Interaction')
    ax.set_xticks(x)
    ax.set_xticklabels(results_df['Question'], rotation=45, ha='right')
    ax.legend()
    ax.grid(True, alpha=0.3, linestyle='--', linewidth=0.5)
    
    # Add value labels on bars
    for bars in [before_bars, after_bars]:
        for bar in bars:
            height = bar.get_height()
            ax.annotate(f'{int(height)}',
                        xy=(bar.get_x() + bar.get_width()/2, height),
                        xytext=(0, 3),
                        textcoords="offset points",
                        ha='center', va='bottom', fontsize=9)
    
    plt.tight_layout()
    plt.savefig('figures/before_vs_after.png', dpi=300)
    print("Saved: figures/before_vs_after.png")
    plt.close()
    
    # 4. Improvement percentage chart
    fig, ax = plt.subplots(figsize=(10, 6))
    
    # Filter out infinite or NaN values for plotting
    valid_improvements = results_df[results_df['Improvement_%'].apply(lambda x: isinstance(x, (int, float)) and not np.isinf(x))]
    
    if not valid_improvements.empty:
        bars = ax.bar(valid_improvements['Question'], valid_improvements['Improvement_%'],
                     color=['red' if x < 0 else 'green' for x in valid_improvements['Improvement_%']])
        ax.set_xlabel('Question Type')
        ax.set_ylabel('Improvement (%)')
        ax.set_title('Percentage Improvement After Using 3D Model')
        ax.set_xticklabels(valid_improvements['Question'], rotation=45, ha='right')
        ax.axhline(y=0, color='black', linestyle='-', linewidth=0.5)
        
        # Add value labels
        for bar in bars:
            height = bar.get_height()
            ax.annotate(f'{height:.0f}%',
                        xy=(bar.get_x() + bar.get_width()/2, height),
                        xytext=(0, 3 if height >= 0 else -15),
                        textcoords="offset points",
                        ha='center', va='bottom' if height >= 0 else 'top',
                        fontsize=9)
        
        plt.tight_layout()
        plt.savefig('figures/improvement_percentage.png', dpi=300)
        print("Saved: figures/improvement_percentage.png")
        plt.close()

print("\n" + "="*50)
print("ANALYSIS COMPLETE")
print("="*50)
print("\nSummary:")
print(f"- Total respondents: {len(df)}")
if results:
    total_before = sum([r['Before'] for r in results])
    total_after = sum([r['After'] for r in results])
    print(f"- Total correct before: {total_before}")
    print(f"- Total correct after: {total_after}")
    print(f"- Overall improvement: {((total_after - total_before) / total_before * 100):.1f}%" if total_before > 0 else "- Overall improvement: N/A")
print(f"- Visualizations saved to 'figures/' directory")
print(f"- Hypothesis test result: {'Significant improvement' if 't_statistic' in locals() and t_statistic > t_critical else 'No significant improvement'}")