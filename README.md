# Boston Housing Price Prediction

A machine learning web application that predicts median house values using **Gradient Boosting Regression** and an interactive **Streamlit** interface.

## Live Demo

**Try the application:** [Boston Housing Price Predictor](https://boston-housing-prediction-ajyuts9kujvq9cxygpukxw.streamlit.app/)

## Project Overview

This project uses machine learning to estimate median house values based on property and neighbourhood characteristics from the historical Boston Housing dataset.

The project covers the complete machine learning workflow, including data preparation, exploratory analysis, model training, evaluation, model persistence, web application development, version control and cloud deployment.

## Features

- Interactive web-based prediction interface.
- Gradient Boosting Regression model.
- 13 input features for property and neighbourhood information.
- Real-time house value predictions.
- Model evaluation and comparison.
- Deployed using Streamlit Community Cloud.

## Technologies Used

| Technology | Purpose |
|---|---|
| Python | Programming language |
| Pandas | Data manipulation |
| NumPy | Numerical computing |
| Scikit-learn | Machine learning |
| Joblib | Model persistence |
| Streamlit | Web application |
| Matplotlib | Data visualisation |
| Jupyter Notebook | Model development |
| Git & GitHub | Version control |

# Machine Learning Model

Several regression algorithms were evaluated:

- Linear Regression
- Decision Tree Regression
- Random Forest Regression
- Gradient Boosting Regression

**Selected model: Gradient Boosting Regressor**

### Model Performance

Evaluation on the held-out test dataset:

| Metric | Result |
|---|---:|
| Mean Absolute Error (MAE) | 2.69 |
| Mean Squared Error (MSE) | 17.01 |
| Root Mean Squared Error (RMSE) | 4.12 |
| R² Score | 0.7911 |

The model achieved an R² score of approximately 79.11% on the test dataset.

### Feature Importance

The most influential features identified by the trained model were:

| Feature | Importance |
|---|---:|
| LSTAT | 0.4892 |
| RM | 0.3150 |
| PTRATIO | 0.0582 |
| DIS | 0.0528 |

These values represent the model's learned feature importance, not causal effects.

## Input Features

The application uses 13 features:

`CRIM`, `ZN`, `INDUS`, `CHAS`, `NOX`, `RM`, `AGE`, `DIS`, `RAD`, `TAX`, `PTRATIO`, `B`, and `LSTAT`.

## Project Structure

```text
Boston-Housing-Prediction/
│
├── app.py
├── requirements.txt
├── README.md
├── .gitignore
│
├── data/
│   ├── BostonHousing.csv
│   ├── BostonHousing_train.csv
│   └── BostonHousing_test.csv
│
├── models/
│   └── models/
│       ├── boston_housing_model.pkl
│       ├── feature_names.pkl
│       └── model_development.ipynb
│
└── sample.ipynb
```

## Installation and Setup

### 1. Clone the repository

```bash
git clone https://github.com/Des-star-droid/Boston-Housing-Prediction.git
```

### 2. Navigate into the project

```bash
cd Boston-Housing-Prediction
```

### 3. Create a virtual environment

```bash
python -m venv .venv
```

### 4. Activate the environment

Windows PowerShell:

```powershell
.venv\Scripts\Activate.ps1
```

### 5. Install dependencies

```bash
pip install -r requirements.txt
```

### 6. Run the application

```bash
streamlit run app.py
```

## Deployment

The application is deployed using Streamlit Community Cloud and the source code is maintained on GitHub.

**Live application:** https://boston-housing-prediction-ajyuts9kujvq9cxygpukxw.streamlit.app/

## Limitations and Responsible Use

This project uses the historical Boston Housing dataset, which reflects housing conditions and socioeconomic variables from a particular historical context.

The dataset contains limitations and ethically problematic variables. Its predictions should not be interpreted as modern property valuations or used for real-world lending, housing or investment decisions.

The application is intended for educational and machine learning demonstration purposes only.

## Author

**Des-star-droid**

GitHub: [@Des-star-droid](https://github.com/Des-star-droid)

---

*Developed as an end-to-end machine learning and web application project.*