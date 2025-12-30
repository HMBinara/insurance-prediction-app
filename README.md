# 🏥 Insurance Cost Prediction App

A professional Streamlit application that predicts individual medical insurance costs based on personal attributes. This project utilizes a Machine Learning model to provide instant estimates with interactive visualizations.

## 🚀 Features

- **Real-time Prediction**: Instant cost estimation based on user inputs.
- **Interactive Dashboard**: User-friendly interface built with Streamlit.
- **Visual Analytics**:
  - **Cost Index Gauge**: Visual representation of the estimated cost against standard ranges.
  - **Comparative Analysis**: See how your estimated cost compares to average costs by age.
- **Health Metrics**: Automatic BMI calculation and categorization (Underweight, Normal, Overweight, Obese).
- **Responsive Design**: Custom CSS styling for a modern dark-themed look.

## 🛠️ Technologies Used

- **Python**: Core programming language.
- **Streamlit**: For building the web application.
- **Scikit-Learn**: For the machine learning model (Linear Regression).
- **Pandas & NumPy**: For data manipulation.
- **Plotly**: For interactive charts and graphs.

## 📂 Project Structure

```
insurance-prediction-app/
├── insurance.pkl              # Trained Machine Learning Model
├── requirements.txt           # Python dependencies
├── streamlit_insurance_app.py # Main application file
├── style.css                  # Custom CSS for styling
└── README.md                  # Project documentation
```

## 📦 Installation & Setup

1. **Clone the Repository**
   ```bash
   git clone https://github.com/your-username/insurance-prediction-app.git
   cd insurance-prediction-app
   ```

2. **Create a Virtual Environment**
   ```bash
   # Windows
   python -m venv venv
   venv\Scripts\activate

   # Mac/Linux
   python3 -m venv venv
   source venv/bin/activate
   ```

3. **Install Dependencies**
   ```bash
   pip install -r requirements.txt
   ```

4. **Run the Application**
   ```bash
   streamlit run streamlit_insurance_app.py
   ```

## 📊 Usage

1. Open the app in your browser (usually at `http://localhost:8501`).
2. Use the **sidebar** to enter your details:
   - Age
   - Sex
   - BMI
   - Number of Children
   - Smoker Status
   - Region
3. View the **Estimated Annual Cost** and health insights on the main dashboard.

## 🤝 Contributing

Contributions are welcome! Please feel free to submit a Pull Request.

## 📜 License

This project is open-source and available under the [MIT License](LICENSE).

---
Developed by [HMBinara](https://github.com/HMBinara)

