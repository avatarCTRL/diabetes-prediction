# 🩺 Diabetes Prediction

A machine learning project that predicts the likelihood of diabetes based on user-provided health information.

## Installation & Setup

**1. Clone the repository**

```bash
git clone <repository-url>
cd <project-folder>
```

**2. Create a virtual environment**

```bash
python -m venv venv
```

**3. Activate the virtual environment**

Windows:

```bash
source venv/Scripts/activate
```

macOS / Linux:

```bash
source venv/bin/activate
```

**4. Install dependencies**

```bash
pip install -r requirements.txt
```

**5. Train the model**

```bash
python train.py
```

## Run the Application

Open two separate terminals.

**Terminal 1 – Start the API**

```bash
uvicorn api:app --reload
```

**Terminal 2 – Start the application**

```bash
python app.py
```

## Technologies Used

- Python
- Machine Learning
- FastAPI
- Gradio
- Uvicorn

## Dataset Features

- Pregnancies (number of times pregnant)
- Oral glucose tolerance test - OGTT (two hour plasma glucose concentration after 75g anhydrous glucose in mg/dl)
- Blood Pressure (Diastolic Blood Pressure in mmHg)
- Skin Thickness (Triceps skin fold thickness in mm)
- Insulin (2 h serum insulin in mu U/ml)
- BMI (Body Mass Index in kg/m2)
- Age (years)
- Pedigree Diabetes Function ('function that represents how likely they are to get the disease by extrapolating from their ancestor’s history')

## Disclaimer

This project is intended for educational purposes only and should not replace professional medical advice or diagnosis.
