import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
import seaborn as sns


df = pd.read_csv(r"C:\Users\336122\OneDrive - NTT DATA, Inc\Desktop\Projects\Credit Card Reward & benefit Abuse Detection\Data\creditcard.csv")
print(df.head(5))
#  descriptive Summary
summary = df[['Time','Amount','Class']].describe().T
print(summary)

# Fraud Vs legitimate transactions distribution
#       transaction distribution
class_counts = df["Class"].value_counts()
print("transaction counts:")
print(class_counts)

#               calculate percentage distribution
Class_percentage = df["Class"].value_counts(normalize=True)*100
print('\n Transaction percentage: ')
print(Class_percentage)

#        visulaize distrubution
class_counts = df['Class'].value_counts().sort_index()
plt.figure(figsize=(8, 5))

plt.bar(['Legitimate','Fraud'], class_counts.values)

plt.title('Legititimate Vs Fraud Transactions')
plt.xlabel('Transaction Type')
plt.ylabel('Number of Transactions')

for i, value in enumerate (class_counts.values):
    plt.text(i,value, f'{value:,}',ha = 'center', va= 'bottom')

plt.tight_layout()

plt.figure(figsize=(7,7))
plt.pie(class_counts.values,labels=['Legititmate','Fraud'],autopct='%1.2f%%',startangle=90)
plt.title('Transaction class Distribution')
plt.show()

# Transaction amount distribution 
plt.figure(figsize=(10, 5))
plt.hist(df['Amount'],bins=50)
plt.title('Transaction Amount Distribution')
plt.xlabel('Transaction Amount')
plt.ylabel('Frequency')
plt.tight_layout()
plt.show()

# calculate statistical Measures
print("Mean:",df['Amount'].mean())
print("Skewness:",df['Amount'].skew())
print("Standard Deviation:",df['Amount'].std())

# Task 6 outliner Detection using IQR
# calculate IQR
q1 = df['Amount'].quantile(0.25)
q3 = df['Amount'].quantile(0.75)

IQR = q3 - q1
lower_limit = q1 - (1.5 * IQR)
upper_limit =  q3 + (1.5 * IQR)
print("Q1:",q1)
print("Q3:", q3)
print("Upper Limit:",upper_limit)
print("Lower Limit:", lower_limit)

#  visualize outliers
plt.figure(figsize= (10,5))
sns.boxplot(x=df['Amount'])
plt.title('Transaction Amount Outlier Detection')
plt.xlabel('Transaction Amount')
plt.show()

# Task 7: Time-Based Transaction analysis
#  convert Transaction time into hours
df['Hour']= (df['Time']// 3600).astype(int)
print(df[['Time','Hour']].head(10))

# calculate total Transaction per hour
hourly_transactions = df.groupby('Hour').size()

print(hourly_transactions)

# calculate fraud transactions per hour
hourly_fraud = df.groupby('Hour')['Class'].sum()

print(hourly_fraud)

# calculate hourly fraud Percentage
hourly_analysis = df.groupby('Hour').agg(total_transactions = ('Class','count'),
                                         Fraud_transactions = ('Class', 'sum'))
hourly_analysis['Fraud_percentage']= (
    hourly_analysis['Fraud_transactions']/ hourly_analysis['total_transactions']
)*100
print(hourly_analysis)

# visualize hourly fraud percentage
plt.figure(figsize=(12,5))
plt.plot(hourly_analysis.index,
         hourly_analysis['Fraud_percentage'],marker= 'o'
         )
plt.title('Fraud percentage by Transaction Hour')
plt.xlabel('Elapsed Hour')
plt.ylabel('Fraud percentage (%)')
plt.grid()
plt.tight_layout()
plt.show()

#  Task 8 Fraud Vs Legitimate Transactions Amount Comparison

#  Calculate average transaction amount
amount_comparison = df.groupby('Class')['Amount'].mean()
print(amount_comparison)

# calculate descriptive statistics
amount_stats = df.groupby('Class')['Amount'].agg(['count','mean','median','min','max','std'])
print(amount_stats)
#  create a box plot
plt.figure(figsize=(9, 5))

sns.boxplot(data= df, x = 'Class', y = 'Amount')
plt.title("Fraud Vs Legitimate Transaction Amount")
plt.xlabel('Transaction Type (0= Legitimate, 1 = Fraud)')
plt.ylabel('Transaction Amount')

plt.tight_layout()
plt.show()

plt.figure(figsize=(7, 5))
plt.bar(['Legitimate','Fraud'], amount_comparison.values)
plt.title('Average Transaction Amount Comparison')
plt.ylabel('Average Amount')
plt.tight_layout()
plt.show()

#  compare average amounts
plt.bar(['legitimate', 'Fraud'], amount_comparison.values)
plt.title('Average Transaction Amount Comparsion')
plt.ylabel('Average Amount')
plt.tight_layout()
plt.show()


# Task 9: V1-V28 Feature Distribution Analysis

# 1. Select V1-V28 features
features = [f'V{i}' for i in range(1, 29)]
print(df[features].head())


# 2. Calculate descriptive statistics
feature_stats = df[features].describe().T
print(feature_stats)


# 3. Calculate Fraud vs Legitimate averages
feature_comparison = df.groupby('Class')[features].mean().T

feature_comparison.columns = ['Legitimate_Average', 'Fraud_Average']

feature_comparison['Difference'] = (
    feature_comparison['Fraud_Average'] -
    feature_comparison['Legitimate_Average']
)

print(feature_comparison)


# 4. Identify top 10 features with largest average differences
feature_comparison['Absolute_Difference'] = (
    feature_comparison['Difference'].abs()
)

top_features = feature_comparison.sort_values(
    by='Absolute_Difference',
    ascending=False
)

print(top_features.head(10))

#  Task 10              Correlation Analysis
#  Calculate correlation Matrix
correlation = df.corr(numeric_only= True)
print(correlation)

# visulaize correlation using Heatmap
plt.figure(figsize=( 16, 12))
sns.heatmap(correlation, cmap= 'coolwarm', center= 0, linewidths=0.1)
plt.title("Credit Card Transactions Heatmap")
plt.tight_layout()
plt.show()

#  find feature correlated with fraud
fraud_correlation = correlation['Class'].drop('Class')

fraud_correlation = fraud_correlation.sort_values(key =abs, ascending= False)
print(fraud_correlation)
#  visulaize the top 10 correlation feature

top_corr = fraud_correlation.head(10)
plt.figure(figsize=(10, 6))
sns.barplot(x = top_corr.values, y = top_corr.index)
plt.title ("Top 10 Fetaures correlation with fraud")
plt.xlabel("correlation with Fraud")
plt.ylabel("feature")
plt.tight_layout()
plt.show()

# Task 11               Feature Relationship

selected_features = ['V14', 'V12', 'V10', 'V17', 'V16']

fig, axes = plt.subplots(3, 2, figsize=(14, 12))

for feature, ax in zip(selected_features, axes.flatten()):
    sns.boxenplot(
        data=df,
        x='Class',
        y=feature,
        ax=ax
    )

    ax.set_title(f'{feature}: Fraud vs Legitimate')
    ax.set_xlabel('Transaction Class')
    ax.set_ylabel(feature)

# Remove the unused 6th subplot
fig.delaxes(axes.flatten()[-1])

plt.tight_layout()
plt.show()


# compare feature distributions
plt.figure(figsize= (8, 4))
sns.kdeplot(
    data= df[df['Class']== 1],
    x= feature,
    label = 'Fraud',
    fill= True
)
plt.title(f'Distribution Comparison: {feature}')
plt.legend()
plt.tight_layout()
plt.show()

#  Task 12 :                Statistical Hypothesis Testing

from scipy.stats import mannwhitneyu
import pandas as pd

selected_features = ['V14', 'V12', 'V10', 'V17', 'V16']

result = []

for feature in selected_features:
    legitimate = df[df['Class'] == 0][feature]
    fraud = df[df['Class'] == 1][feature]

    statistic, p_value = mannwhitneyu(
        legitimate,
        fraud,
        alternative='two-sided'
    )

    result.append({
        'feature': feature,
        'p_value': p_value,
        'significant': p_value < 0.05
    })

hypothesis_results = pd.DataFrame(result)

print(hypothesis_results)


#           Task 13: Advanced Fraud Pattern Analysis
# create transaction amount categories
df['Amount_range'] = pd.cut(df['Amount'],bins= [-0.01,50,100,500,1000, float('inf')],
                            labels=['Below 50','50-99','100-499','500-999','1000+']
                            )
# calculate fraud rate by amount range
amount_fraud = df.groupby('Amount_range',observed = False).agg(total_transactions = ('Class','count'),
                                                               Fraud_transactions = ('Class','sum')
                                                               )
amount_fraud['Fraud_rate']= (amount_fraud['Fraud_transactions']/amount_fraud['total_transactions'])*100
print(amount_fraud) 
# calculate fraud rate by elapsed hour
hour_fraud = df.groupby('Hour').agg(Total = ('Class','count'), fraud = ('Class','sum'))
hour_fraud['Fraud_rate']= (hour_fraud['fraud']/hour_fraud['Total'])*100
print(hour_fraud.sort_values('Fraud_rate',ascending= False).head(10))

# visulaize fraud_rate by amount range
plt.figure(figsize=(9, 5))
sns.barplot(
    x= amount_fraud.index.astype(str),
    y= amount_fraud['Fraud_rate']
)
plt.title('Fraud Rate by Transaction Amount Range')
plt.xlabel('Transaction Amount Range')
plt.ylabel('Fraud Rate (%)')
plt.tight_layout()
plt.show()

# Visulaize fraud rate by elapsed hour
plt.figure(figsize=(12, 5))
plt.plot(
    hour_fraud.index, 
    hour_fraud['Fraud_rate'],
      marker = 'o'
) 
plt.title('Fraud rate by elapsed Hour')
plt.xlabel('Elapsed Hour')
plt.ylabel('Fraud Rate (%)')
plt.grid()
plt.tight_layout()
plt.show()

#               Task 14. Final Fraud Analytics Summary
total_transactions = len(df)

total_fraud = df['Class'].sum()

total_legitimate = total_transactions - total_fraud

fraud_percentage = (
    total_fraud / total_transactions
) * 100

legitimate_percentage = (
    total_legitimate / total_transactions
) * 100

total_fraud_amount = df.loc[
    df['Class'] == 1, 'Amount'
].sum()

average_fraud_amount = df.loc[
    df['Class'] == 1, 'Amount'
].mean()
#    Create a Business Summary
business_summary = pd.DataFrame({
    'Metric': [
        'Total Transactions',
        'Fraud Transactions',
        'Legitimate Transactions',
        'Fraud Percentage',
        'Total Fraud Amount',
        'Average Fraud Amount'
    ],
    'Value': [
        total_transactions,
        total_fraud,
        total_legitimate,
        round(fraud_percentage, 4),
        round(total_fraud_amount, 2),
        round(average_fraud_amount, 2)
    ]
})

print(business_summary)

# Export the Summary
business_summary.to_csv(
    'fraud_business_summary.csv',
    index=False
)


#               Task 15. Business Insights & Recommendations

# Generate Final Findings
print("========== FRAUD ANALYTICS FINDINGS ==========")

print("1. Total Transactions:",
      len(df))

print("2. Fraud Transactions:",
      df['Class'].sum())

print("3. Fraud Percentage:",
      round(df['Class'].mean() * 100, 4), "%")

print("4. Average Transaction Amount:",
      round(df['Amount'].mean(), 2))

print("5. Average Fraud Amount:",
      round(df[df['Class'] == 1]['Amount'].mean(), 2))

print("6. Average Legitimate Amount:",
      round(df[df['Class'] == 0]['Amount'].mean(), 2))

print("7. Highest Fraud Amount:",
      df[df['Class'] == 1]['Amount'].max())

print("8. Total Fraud Amount:",
      round(df[df['Class'] == 1]['Amount'].sum(), 2))

# Save Final Findings
findings = pd.DataFrame({
    'Finding': [
        'Fraud Percentage',
        'Average Transaction Amount',
        'Average Fraud Amount',
        'Average Legitimate Amount',
        'Total Fraud Amount'
    ],
    'Value': [
        df['Class'].mean() * 100,
        df['Amount'].mean(),
        df[df['Class'] == 1]['Amount'].mean(),
        df[df['Class'] == 0]['Amount'].mean(),
        df[df['Class'] == 1]['Amount'].sum()
    ]
})

findings.to_csv(
    'final_eda_findings.csv',
    index=False
)
