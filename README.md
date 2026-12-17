
# TransitPulse 🚌

**An AI-Powered Public Transport Assistant for Smarter Urban Mobility.**

TransitPulse is a machine learning-based public transport assistant prototype designed for Bengaluru. It combines journey planning, passenger demand prediction, and interactive transport analytics through a REST API and dashboard.

## 🚀 Features

- **Journey Planner:** Search sample routes and stops and find direct journeys.
- **Machine Learning:** Random Forest regression for passenger demand prediction.
- **Synthetic Dataset:** Generates passenger demand data for model training and evaluation.
- **REST API:** FastAPI service for route search, journey planning, and demand predictions.
- **Interactive Dashboard:** Streamlit dashboard with Plotly visualizations.
- **Demand Analytics:** Compare predicted passenger demand across different sample routes.
- **Interactive Map:** Folium map displaying illustrative Bengaluru stop locations.
- **Automated Testing:** Pytest test cases for API endpoints and journey planning.

## 🛠️ Technology Stack

| **Category** | **Technologies** |
|---|---|
| Programming | Python 3.11 |
| Data Processing | Pandas, NumPy |
| Machine Learning | Scikit-learn, Random Forest |
| API Development | FastAPI, Uvicorn |
| Dashboard | Streamlit, Plotly |
| Mapping | Folium, Streamlit-Folium |
| Model Storage | Joblib |
| Testing | Pytest, HTTPX |

## 🏗️ Project Architecture

```text
          Sample Transport Data
                    |
                    v
           Data Processing
                    |
          +---------+---------+
          |                   |
          v                   v
     Route Service       Demand Dataset
          |                   |
          v                   v
    Journey Planner     Random Forest
          |                   |
          |                   v
          |             Demand Prediction
          |                   |
          +---------+---------+
                    |
                    v
                 FastAPI
                    |
                    v
             Streamlit Dashboard
                    |
          +---------+---------+
          |         |         |
          v         v         v
       Journey   Plotly    Folium
       Planner   Charts      Map
```

## 📂 Project Structure

```text
TransitPulse/
│
├── app/
│   ├── api/
│   ├── core/
│   ├── models/
│   ├── services/
│   └── main.py
│
├── ml/
│   ├── generate_demand_data.py
│   └── train_demand_model.py
│
├── dashboard/
│   └── transit_dashboard.py
│
├── data/
│   ├── raw/
│   └── processed/
│
├── artifacts/
│   └── demand_model.pkl
│
├── tests/
│   └── test_api.py
│
├── docs/
├── requirements.txt
├── .gitignore
└── README.md
```

## ⚙️ Installation and Setup

### 1. Clone the repository

```bash
git clone YOUR_GITHUB_REPOSITORY_URL
cd TransitPulse
```

### 2. Create a virtual environment

```bash
python -m venv .venv
```

Activate it on Windows:

```powershell
.venv\Scripts\Activate.ps1
```

### 3. Install dependencies

```bash
python -m pip install -r requirements.txt
```

### 4. Generate the passenger demand dataset

```bash
python ml/generate_demand_data.py
```

### 5. Train the machine learning model

```bash
python ml/train_demand_model.py
```

### 6. Start the FastAPI server

```bash
python -m uvicorn app.main:app --reload
```

API documentation:

[http://127.0.0.1:8000/docs](http://127.0.0.1:8000/docs)

### 7. Launch the Streamlit dashboard

Open another terminal and run:

```bash
streamlit run dashboard/transit_dashboard.py
```

Dashboard:

[http://localhost:8501](http://localhost:8501)

## 🧪 Running Tests

Execute the automated tests:

```bash
python -m pytest tests/ -v
```

**Test results:** 10 tests passed.

## 📊 Model Information

- Algorithm: Random Forest Regressor
- Task: Passenger demand regression
- Input features: Route, travel hour, weekend, and peak-hour indicators
- Output: Predicted passenger count and demand classification

**Model Evaluation:**

- Mean Absolute Error (MAE): 9.68
- R² Score: 0.899

*Evaluation metrics are based on synthetic training data.*

## 📁 Dataset

This project uses sample Bengaluru transport routes, illustrative stop coordinates, and a synthetically generated passenger demand dataset.

It does not use verified live BMTC passenger or vehicle data.

## ⚠️ Disclaimer

TransitPulse is an educational portfolio project. Route information, map coordinates, journey estimates, and passenger demand predictions are illustrative and should not be treated as verified real-world BMTC transport information.

## 👩‍💻 Author

**Megha**

GitHub: [https://github.com/meghab608-lgtm](https://github.com/meghab608-lgtm)

---

⭐ If you find this project interesting, feel free to explore the repository!
