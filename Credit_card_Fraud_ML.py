# Data Handling
import pandas as pd
import numpy as no 

# data visualization 
import matplotlib.pyplot as plt
import seaborn as sns

# data prepartion
from sklearn.model_selection import train_test_split
from sklearn.preprocessing import StandardScaler

# Machine Learning Model
from sklearn.linear_model import LogisticRegression
from sklearn.ensemble import RandomForestClassifier

#  model evaluation
from sklearn.metrics import(
    classification_report,
    confusion_matrix,
    precision_score,
    f1_score,
    average_precision_score,
    precision_recall_curve
)

#  Handle imbalance dataset
from imblearn.over_sampling import SMOTE

#  Load dataset 
df = pd.read_csv(r"C:\Users\336122\OneDrive - NTT DATA, Inc\Desktop\Projects\Credit Card Reward & benefit Abuse Detection\Data\creditcard.csv")
print(df.head())
print('dataset shape :', df.shape)
print("column:", df.columns.tolist())

# check class distribution
print("class distrubtion ")
print(df["Class"].value_counts())

# calculate percentage distrubtion
print("\n Class Percentage: ")
print(df["Class"].value_counts(normalize=True)*100)

# count fraud and legitimate trnascation 
fraud_count = (df["Class"]==1).sum()
legitimate_count = (df["Class"]==0).sum()

print("\nFraud Transactions:  ",fraud_count)
print("Legitimate Transactions:", legitimate_count)

#  seperate features and Target
x= df.drop("Class", axis =1)
y = df["Class"]

print("Features Shape: ",x.shape)
print("Features Shape: ",y.shape)

# split dataset into tarining and testing set

x_train, x_test, y_train, y_Test = train_test_split(
    x, y, test_size= 0.20,
    random_state= 42,
    stratify= y
)
print('Training data:', x_train.shape)
print('Training data:', y_train.shape)
sum(y_Test ==1)

#  Feauture scaling

from sklearn.preprocessing import StandardScaler
from imblearn.over_sampling import SMOTE
import pandas as pd

# Step 1: Initialize StandardScaler
scaler = StandardScaler()

# Create copies of training and testing data
x_train_scaled = x_train.copy()
x_test_scaled = x_test.copy()

# Step 2: Fit scaler only on training data
x_train_scaled[["Time", "Amount"]] = scaler.fit_transform(
    x_train[["Time", "Amount"]]
)

# Step 3: Apply the same scaler to testing data
x_test_scaled[["Time", "Amount"]] = scaler.transform(
    x_test[["Time", "Amount"]]
)

print("Feature Scaling Completed!")
print("Training Shape:", x_train_scaled.shape)
print("Testing Shape:", x_test_scaled.shape)


# Step 4: Apply SMOTE to training data only
smote = SMOTE(random_state=42)

x_train_smote, y_train_smote = smote.fit_resample(
    x_train_scaled, y_train
)

# Step 5: Check class distribution
print("\nBefore SMOTE:")
print(y_train.value_counts())

print("\nAfter SMOTE:")
print(pd.Series(y_train_smote).value_counts())

print("\nNew Training Shape:", x_train_smote.shape)

# logistic Regression Model 
logistic_model = LogisticRegression(max_iter=1000, random_state= 42)

# Train the model
logistic_model.fit(x_train_smote, y_train_smote)

print("Logistic regression Model Trained Successfully!")

#  predict test daata
y_pred_lr = logistic_model.predict(x_test_scaled)
print("predictions Completed !")
# model Evalution 

from sklearn.metrics import (
    accuracy_score,
    precision_score,
    recall_score,
    f1_score,
    average_precision_score,
    confusion_matrix,
    classification_report
)
print("Accuracy:" ,accuracy_score(y_Test, y_pred_lr))
print("Precison:", precision_score(y_Test, y_pred_lr))
print("Recall:", recall_score(y_Test, y_pred_lr))
print("F1 Score:", f1_score(y_Test, y_pred_lr))

#  PR-AUC
y_prob_lr = logistic_model.predict_proba(x_test_scaled)[:,1]
print("PR- AUC: ", average_precision_score(y_Test, y_pred_lr))

# confusion Matrix
print("\n classification report: ")
print(classification_report(y_Test, y_pred_lr))

# store logistic Regression reults

lr_results = {"Model": "Logistic_regression",
              "Accuracy": accuracy_score(y_Test, y_pred_lr),
              "Precision": precision_score(y_Test, y_pred_lr),
              "recall": precision_score(y_Test, y_pred_lr),
              "F1 Score": f1_score(y_Test, y_pred_lr),
              "PR - AUC": average_precision_score(y_Test, y_pred_lr)
              }
print(pd.DataFrame([lr_results]))

# decison Tree Model
from sklearn.tree import DecisionTreeClassifier
dt_model = DecisionTreeClassifier(
    max_depth=8,
    min_samples_split=10,
    min_samples_leaf=5,
    random_state= 42,
    class_weight="balanced"
)

# Train the model
dt_model.fit(x_train_smote,y_train_smote)
print("decison Tree model trained successfully!")

# decision Tree prediction 
y_pred_dt = dt_model.predict(x_test_scaled)
print("decision Tress Preditions Completed!")

# decision Tress evaluation 
print("Accuracy:", accuracy_score(y_Test, y_pred_lr))
print("Precision:", precision_score(y_Test, y_pred_lr))
print("recall:", precision_score(y_Test, y_pred_lr))
print("F1 Score: ", f1_score(y_Test, y_pred_lr))
# PR-AUC
y_prob_dt = dt_model.predict_proba(x_test_scaled)[:,1]
print("PR-AUC:", average_precision_score(y_Test, y_prob_dt))

# confusion matrix
print("\nConfusion matrix:")
print(confusion_matrix(y_Test,y_pred_dt))

# classification report
print('\n classification report:')
print(classification_report(y_Test, y_pred_dt))

# store Decion Tree results 

dt_results ={"Model": "Decision Tree",
              "Accuracy": accuracy_score(y_Test, y_pred_dt),
              "Precision": precision_score(y_Test, y_pred_dt),
              "recall": precision_score(y_Test, y_pred_dt),
              "F1 Score": f1_score(y_Test, y_pred_dt),
              "PR - AUC": average_precision_score(y_Test, y_pred_dt)
              }
print(pd.DataFrame([dt_results]))


# random forset model
from sklearn.ensemble import RandomForestClassifier
rf_model = RandomForestClassifier(
    n_estimators= 100,
    max_depth= 12,
    min_samples_split= 10,
    min_samples_leaf= 5,
    random_state= 42,
    n_jobs= 2
)
# train the model
rf_model.fit(x_train_smote,y_train_smote)
print("random Forest model Trained successfuly!!!")

# Random Forest Prediction
y_pred_rf = rf_model.predict(x_test_scaled)

# Prediction Probabilities
y_prob_rf = rf_model.predict_proba(x_test_scaled)[:, 1]

# Model Evaluation
print("RANDOM FOREST RESULTS")
print("-----------------------")

print("Accuracy:", accuracy_score(y_Test, y_pred_rf))
print("Precision:", precision_score(y_Test, y_pred_rf))
print("Recall:", recall_score(y_Test, y_pred_rf))
print("F1 Score:", f1_score(y_Test, y_pred_rf))
print("PR-AUC:", average_precision_score(y_Test, y_prob_rf))

# Confusion Matrix
print("\nConfusion Matrix:")
print(confusion_matrix(y_Test, y_pred_rf))

# Classification Report
print("\nClassification Report:")
print(classification_report(y_Test, y_pred_rf))

# Save Random Forest Results
rf_results = {
    "Model": "Random Forest",
    "Accuracy": accuracy_score(y_Test, y_pred_rf),
    "Precision": precision_score(y_Test, y_pred_rf),
    "Recall": recall_score(y_Test, y_pred_rf),
    "F1 Score": f1_score(y_Test, y_pred_rf),
    "PR-AUC": average_precision_score(y_Test, y_prob_rf)
}

print("\nRandom Forest results saved successfully!")
from xgboost import XGBClassifier
print("XGBoost imported successfully!")

from xgboost import XGBClassifier

from sklearn.metrics import (
    accuracy_score,
    precision_score,
    recall_score,
    f1_score,
    average_precision_score,
    confusion_matrix,
    classification_report
)

# XGBoost Model
Xgb_model = XGBClassifier(
    n_estimators=100,
    max_depth=5,
    learning_rate=0.1,
    subsample=0.8,
    colsample_bytree=0.8,
    random_state=42,
    eval_metric="logloss",
    n_jobs=2
)

# Train Model
Xgb_model.fit(x_train_smote, y_train_smote)

print("XGBoost Model Trained Successfully!")

# XGBoost Predictions
y_pred_xgb = Xgb_model.predict(x_test_scaled)

# Prediction Probabilities
y_prob_xgb = Xgb_model.predict_proba(x_test_scaled)[:, 1]

# Model Evaluation
print("\nXGBOOST RESULTS")
print("-----------------------")

print("Accuracy:", accuracy_score(y_Test, y_pred_xgb))
print("Precision:", precision_score(y_Test, y_pred_xgb))
print("Recall:", recall_score(y_Test, y_pred_xgb))
print("F1 Score:", f1_score(y_Test, y_pred_xgb))
print("PR-AUC:", average_precision_score(y_Test, y_prob_xgb))

# Confusion Matrix
print("\nConfusion Matrix:")
print(confusion_matrix(y_Test, y_pred_xgb))

# Classification Report
print("\nClassification Report:")
print(classification_report(y_Test, y_pred_xgb))

# Save XGBoost Results
xgb_results = {
    "Model": "XGBoost",
    "Accuracy": accuracy_score(y_Test, y_pred_xgb),
    "Precision": precision_score(y_Test, y_pred_xgb),
    "Recall": recall_score(y_Test, y_pred_xgb),
    "F1 Score": f1_score(y_Test, y_pred_xgb),
    "PR-AUC": average_precision_score(y_Test, y_prob_xgb)
}

print("\nXGBoost results saved successfully!")
# compare all four models
results_df = pd.DataFrame([{
    "Model": "Logistic Regression",
    "Accuracy": accuracy_score(y_Test, y_pred_lr),
    "Precision": precision_score(y_Test, y_pred_lr),
    "F1 Score": f1_score(y_Test, y_pred_lr),
    "PR-AUC":average_precision_score(y_Test, y_pred_lr)
},
{
    "Model": "Decision Tress",
    "Accuracy": accuracy_score(y_Test, y_pred_dt),
    "Precision": precision_score(y_Test, y_pred_dt),
    "Recall": recall_score(y_Test, y_pred_dt),
    "F1 Score": f1_score(y_Test, y_pred_dt),
    "PR-AUC": average_precision_score(y_Test, y_pred_dt)
},
{
    "Model": "Random Forest",
    "Accuracy": accuracy_score(y_Test, y_pred_rf),
    "Precision": precision_score(y_Test, y_pred_rf),
    "Recall": recall_score(y_Test, y_pred_rf),
    "F1 Score": f1_score(y_Test, y_pred_rf),
    "PR-AUC": average_precision_score(y_Test, y_pred_rf)
},
{
     "Model": "XGBoost",
        "Accuracy": accuracy_score(y_Test, y_pred_xgb),
        "Precision": precision_score(y_Test, y_pred_xgb),
        "Recall": recall_score(y_Test, y_pred_xgb),
        "F1 Score": f1_score(y_Test, y_pred_xgb),
        "PR-AUC": average_precision_score(y_Test, y_pred_xgb)
}
])

print("Machine Learning Model Comparison")
print("---------------------------------")

print(results_df.round(4).to_string(index=False))
results_df.to_csv("model_comparsion_results.csv",index= False)
print("\nModel comparsion saved Successfully !")
# model performance Comparion chart
metrics = ["Precision","Recall","F1 Score","PR-AUC"]
results_plot = results_df.set_index("Model")[metrics]
results_plot.plot(
    kind= "bar",
    figsize=(12,6),
    width = 0.8
)
plt.title("ML Model Preformance comparsion")
plt.ylabel("Score")
plt.xlabel("machine Learning Model")
plt.ylim(0,1)
plt.xticks(rotation = 0)
plt.legend(loc ="lower right")
plt.tight_layout()
plt.show()

# Confusion Matrix for All Four Models

models = {
    "Logistic Regression": y_pred_lr,
    "Decision Tree": y_pred_dt,
    "Random Forest": y_pred_rf,
    "XGBoost": y_pred_xgb
}

fig, axes = plt.subplots(2, 2, figsize=(12, 9))

for ax, (name, predictions) in zip(axes.flatten(), models.items()):

    cm = confusion_matrix(y_Test, predictions)

    sns.heatmap(
        cm,
        annot=True,
        fmt="d",
        cmap="Blues",
        ax=ax
    )

    ax.set_title(name)
    ax.set_xlabel("Predicted")
    ax.set_ylabel("Actual")

plt.tight_layout()
plt.show()

# Feature Importance Analysis

rf_importance = pd.Series(
    rf_model.feature_importances_,
    index=x_train_smote.columns
).sort_values(ascending=False).head(10)

xgb_importance = pd.Series(
    Xgb_model.feature_importances_,
    index=x_train_smote.columns
).sort_values(ascending=False).head(10)

# Create charts
fig, axes = plt.subplots(1, 2, figsize=(15, 6))

rf_importance.sort_values().plot(
    kind="barh",
    ax=axes[0]
)
axes[0].set_title("Random Forest - Top 10 Features")
axes[0].set_xlabel("Importance Score")

xgb_importance.sort_values().plot(
    kind="barh",
    ax=axes[1]
)
axes[1].set_title("XGBoost - Top 10 Features")
axes[1].set_xlabel("Importance Score")

plt.tight_layout()
plt.show()

# Save feature importance
pd.DataFrame({
    "Feature": rf_importance.index,
    "Random Forest Importance": rf_importance.values
}).to_csv("random_forest_feature_importance.csv", index=False)

pd.DataFrame({
    "Feature": xgb_importance.index,
    "XGBoost Importance": xgb_importance.values
}).to_csv("xgboost_feature_importance.csv", index=False)

print("Feature Importance Analysis Completed!")

