# 🚢 Titanic Survival Prediction – End-to-End Machine Learning Project
## 📌 Project Overview
This project demonstrates an end-to-end machine learning pipeline built on the Titanic dataset, starting from raw data analysis to real-time survival prediction using Kafka.
The primary goal is to predict whether a passenger would survive the Titanic disaster based on personal and travel information such as age, gender, passenger class, fare, and family size.

The project is designed to closely resemble real-world ML systems, covering:
- Data cleaning and analysis
- Feature engineering
- Model training and evaluation
- Real-time prediction using streaming data
- Scalable deployment using Docker
- Interactive prediction interface using Streamlit

## Project Structure
titanic_project/
data/ → Raw, cleaned, and feature-engineered datasets
notebook/ → Jupyter notebooks (EDA, cleaning, feature engineering, modeling)
models/ → Trained machine learning models
realtime/ → Kafka producer & consumer for real-time predictions
app.py → Prediction API / application logic
Dockerfile → Docker image configuration
docker-compose.yml → Multi-container setup
requirements.txt → Python dependencies

## 1️⃣ Data Collection & Cleaning

**Folder:** `notebook/`  
**Notebook:** `01_data_cleaning.ipynb`
The Titanic dataset was cleaned and prepared for machine learning.

What was done:
- Removed irrelevant columns such as Name, Ticket, and Cabin
- Handled missing values:
- Age filled using median
- Embarked filled using mode
- Fare filled using median
- Ensured correct data types for all features
- Verified that no missing values remained

Outcome:
A clean, consistent dataset suitable for further analysis and modeling.

## 2️⃣ Feature Engineering

**Folder:** `notebook/`  
**Notebook:** `02_feature_engineering.ipynb`

Additional features were created to improve model performance.

### Steps Performed:
- Created FamilySize feature from SibSp and Parch
- Extracted titles (Mr, Miss, Mrs, etc.) from passenger names
- Grouped rare titles into a single category
- Label encoded categorical variables (Sex, Embarked, Title)
- Removed unnecessary columns after feature extraction

Outcome:
A final, optimized feature set that improved model stability and predictive power.

## 3. Exploratory Data Analysis (EDA)

**Folder:** `notebook/`
**Notebook:** `03_eda.ipynb`
Exploratory Data Analysis was performed to understand patterns and relationships in the data.

### Key insights explored:
- Overall survival rate
- Survival comparison by gender
- Survival comparison by passenger class
- Survival by embarkation port
- Age distribution of survivors vs non-survivors
- Class imbalance in the target variable

### Tools used:
- Pandas
- Matplotlib
- Seaborn

Outcome:
Clear insights into which factors influenced survival, helping guide feature engineering and model selection.

## 4. Model Training & Evaluation

**Folder:** `notebook/`
**Notebook:** `04_model_building_titanic.ipynb`
**Saved model:** `models/random_forest_model.pkl`

Multiple machine learning models were trained and evaluated.

### Models evaluated:
- Logistic Regression
- Random Forest Classifier (selected model)

### Evaluation metrics:
- Accuracy
- Precision
- Recall
- Confusion Matrix
The Random Forest model was selected due to its higher accuracy and robustness.

Outcome:
A trained and serialized model ready for real-time inference.

## 5. Real-Time Prediction System (Kafka Integration)

**Folder:** `realtime/`
This module simulates real-time passenger arrival using Kafka and performs instant survival prediction.

### Components:
### Producer (producer.py)
- Streams passenger data row-by-row to Kafka

### Consumer (consumer.py)
- Listens to Kafka topic
- Loads trained ML model
- Predicts survival in real time

Why Kafka?
- Handles continuous data streams efficiently
- Scales well with high-volume data
- Industry-standard streaming platform

Outcome:
Live survival predictions as new passenger data arrives.

## 6. Streamlit Web Application

**File:** `app.py`
A Streamlit interface allows users to manually input passenger details and receive instant predictions.

### Features:
- User-friendly input form
- Real-time prediction using trained ML model
- Displays survival probability

### Run Streamlit App:
```bash```
streamlit run app.py 

## 7. Docker Integration 
Docker is used to containerize the application and ensure consistency across environments.

Benefits:
- Reproducible setup
- Easy deployment
- Scalable architecture

### Build Docker Image:
```bash```
docker build -t titanic-ml-app . 

### Run with Docker:
```bash```
docker run -p 8501:8501 titanic-ml-app 

### Run Kafka + App with Docker Compose:
```bash```
docker-compose up 

## 8. How to Run the Project (Complete Flow)
### Step 1: Install Dependencies
```bash```
pip install -r requirements.txt

### Step 2: Start Kafka Server
```bash```
kafka-server-start.bat config/kraft/server.properties

### Step 3: Start Kafka Consumer
```bash```
python realtime/consumer.py

### Step 4: Start Kafka Producer
```bash```
python realtime/producer.py

### Step 5 (Optional): Run Streamlit UI
```bash```
streamlit run app.py

##  Project Demo Video
👉 Watch the complete project walkthrough here: 
https://www.youtube.com/watch?v=cRkTiOG0qGY&t=59s
