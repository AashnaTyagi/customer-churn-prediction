# Customer Churn Prediction System

An end-to-end **Machine Learning project** that predicts whether a bank customer is likely to **churn (leave the bank)** using historical customer data.

The project includes **data analysis, feature engineering, model training, evaluation, and deployment through an interactive web application built using Streamlit**.

This project demonstrates how financial institutions can leverage **machine learning and predictive analytics** to identify at-risk customers and improve retention strategies.

---

# Project Overview

Customer churn is a major concern for banks and financial service providers. Retaining existing customers is significantly more cost-effective than acquiring new ones.

This project applies machine learning techniques to analyze customer behavior and predict churn probability, enabling proactive business decisions.

Key capabilities of this system include:

* Customer data preprocessing and cleaning
* Exploratory Data Analysis (EDA)
* Feature engineering
* Machine learning model development
* Model evaluation and comparison
* Interactive prediction interface for real-time predictions

---

# Technologies Used

This project is implemented using the following tools and libraries:

* Python
* Pandas
* NumPy
* Matplotlib
* Seaborn
* Scikit-learn
* XGBoost
* Streamlit

Libraries such as pandas and scikit-learn were used for data processing and modeling, while the interactive interface was built using Streamlit.

---

# Machine Learning Models

Multiple machine learning models were trained and evaluated to determine the most effective predictor for customer churn.

Models implemented:

* Logistic Regression
* Random Forest
* XGBoost

Performance evaluation metrics included:

* Accuracy
* Precision
* Recall
* F1 Score
* ROC-AUC

The best performing model was saved as a **machine learning pipeline** and deployed for real-time predictions.

---

# Project Structure

```
Customer-Churn-Prediction
│
├── app
│   └── app.py
│
├── data
│   └── customer_data.csv
│
├── models
│   └── best_churn_pipeline.pkl
│
├── notebooks
│   └── Analysis.ipynb
│
├── screenshots
│   ├── app_interface1.png
│   ├── app_interface2.png
│   ├── app_interface3.png
│   └── app_interface4.png
│
└── README.md
```

---

# Streamlit Application

The project includes an interactive prediction interface where users can enter customer information and receive real-time churn predictions.

Users can input customer attributes such as:

* Credit score
* Age
* Tenure
* Account balance
* Number of products
* Estimated salary
* Country
* Gender
* Credit card ownership
* Active membership status

The system then predicts whether the customer is likely to churn along with churn probability.

---

# Application Screenshots

### Customer Input Interface

![Input Interface](screenshots/app_interface1.png)

---

### Prediction Result

![Prediction Result](screenshots/app_interface2.png)

---

### Churn Prediction Example

![Churn Example](screenshots/app_interface3.png)

---

### Full Application Interface

![Full Interface](screenshots/app_interface4.png)

---

# Running the Project Locally

### 1. Clone the repository

```
git clone https://github.com/AashnaTyagi/customer-churn-prediction.git
```

### 2. Navigate to project folder

```
cd customer-churn-prediction
```

### 3. Install dependencies

```
pip install -r requirements.txt
```

### 4. Run the Streamlit application

```
streamlit run app/app.py
```

The application will open in your browser at:

```
http://localhost:8501
```

---

# Business Impact

Customer churn prediction helps financial institutions:

* Identify high-risk customers
* Improve targeted retention strategies
* Reduce revenue loss due to churn
* Enhance long-term customer relationships

Predictive analytics solutions like this can provide valuable insights for **data-driven decision making in the financial sector**.

---

# Author

Aashna Tyagi

GitHub: https://github.com/AashnaTyagi
