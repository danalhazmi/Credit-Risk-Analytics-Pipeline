import os
import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns

sns.set_theme(style="whitegrid")
plt.rcParams['figure.figsize'] = [10, 6]

print("🚀 Starting Credit Risk Analytics Pipeline...")

data_file = 'credit_data.csv'

if os.path.exists(data_file):
    df = pd.read_csv(data_file)
    df.columns = df.columns.str.strip()
    
    # 1. Calculate Debt-to-Income Ratio
    df['Debt_to_Income_Ratio'] = df['Loan_Amount'] / df['Annual_Income']
    
    # 2. Visualization 1: Credit Score vs Loan Status
    plt.figure(figsize=(10, 6))
    sns.boxplot(x='Loan_Status', y='Credit_Score', data=df, palette='Set2')
    plt.title('Credit Score Distribution by Loan Status', fontsize=14, pad=15)
    plt.xlabel('Loan Status')
    plt.ylabel('Credit Score')
    plt.tight_layout()
    plt.savefig('credit_score_vs_status.png', dpi=300)
    plt.close()
    print("📊 Generated: credit_score_vs_status.png")
    
    # 3. Visualization 2: Debt-to-Income Ratio vs Loan Status
    plt.figure(figsize=(10, 6))
    sns.barplot(x='Loan_Status', y='Debt_to_Income_Ratio', data=df, palette='Blues_r', errorbar=None)
    plt.title('Average Debt-to-Income Ratio by Loan Status', fontsize=14, pad=15)
    plt.xlabel('Loan Status')
    plt.ylabel('Average Debt-to-Income Ratio')
    plt.tight_layout()
    plt.savefig('debt_to_income_vs_status.png', dpi=300)
    plt.close()
    print("📊 Generated: debt_to_income_vs_status.png")
    
    print("\n🎉 Pipeline executed successfully. All credit risk charts generated.")
else:
    print("❌ Error: credit_data.csv not found.") 