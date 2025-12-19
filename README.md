# BMI Calculator (Streamlit App)

A simple and interactive BMI Calculator built using **Streamlit**.  
The application supports **multiple unit systems** and provides instant BMI classification.

## Features
- User-friendly Streamlit UI
- Supports:
  - Kilograms & Centimeters
  - Pounds & Inches
- Displays BMI category (Underweight, Normal, Overweight, Obese)
- Personalized output using user's name

## Tech Stack
- Python
- Streamlit

## How BMI is Calculated
- Metric:  
  BMI = weight (kg) / (height (m))²
- Imperial:  
  BMI = 703 × weight (lb) / (height (in))²

## How to Run Locally
```bash
pip install -r requirements.txt
streamlit run app.py
