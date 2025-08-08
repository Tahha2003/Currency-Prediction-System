# 💱 Currency Exchange Prediction System

A Streamlit-based web application that predicts currency exchange rates using machine learning models. This project provides real-time currency rate predictions and historical data analysis for major currency pairs.

## 🚀 Features

- **Real-time Currency Data**: Fetches live exchange rates using Yahoo Finance API
- **Multiple Currency Pairs**: Supports USD/PKR, USD/EUR, and USD/CNY
- **Machine Learning Models**: 
  - Linear Regression
  - Random Forest Regressor
  - Decision Tree Regressor
- **Interactive Visualizations**: Matplotlib charts for predictions vs actual values
- **Future Predictions**: Predict exchange rates for up to 30 days ahead
- **Model Performance Metrics**: RMSE and R² scores for model evaluation
- **User-Friendly Interface**: Clean Streamlit web interface

## 🛠️ Technology Stack

- **Frontend**: Streamlit
- **Data Processing**: pandas, numpy
- **Machine Learning**: scikit-learn
- **Data Source**: yfinance (Yahoo Finance API)
- **Visualization**: matplotlib
- **Model Persistence**: joblib

## 📋 Requirements

```txt
streamlit
pandas
numpy
scikit-learn
yfinance
matplotlib
joblib
```

## 🚀 Quick Start

### 1. Clone the Repository
```bash
git clone <repository-url>
cd currency_prediction
```

### 2. Create Virtual Environment (Recommended)
```bash
# Windows
python -m venv venv
venv\Scripts\activate

# macOS/Linux
python3 -m venv venv
source venv/bin/activate
```

### 3. Install Dependencies
```bash
pip install -r requirements.txt
```

### 4. Run the Application
```bash
streamlit run app.py
```

The application will open in your default browser at `http://localhost:8501`

## 📊 Supported Currency Pairs

- **USDPKR**: US Dollar to Pakistani Rupee
- **USDEUR**: US Dollar to Euro
- **USDCNY**: US Dollar to Chinese Yuan

## 🔧 How It Works

1. **Data Collection**: The app fetches historical exchange rate data from Yahoo Finance
2. **Feature Engineering**: Uses other currency rates as features to predict the target currency
3. **Model Training**: Trains three different ML models on the historical data
4. **Prediction**: Generates predictions using the trained models
5. **Evaluation**: Compares model performance using RMSE and R² metrics
6. **Visualization**: Displays results in interactive charts

## 📈 Model Performance

The application evaluates three machine learning models:
- **Linear Regression**: Best for linear relationships
- **Random Forest**: Handles non-linear patterns well
- **Decision Tree**: Provides interpretable predictions

## 🎯 Usage Guide

1. **Select Date Range**: Choose start and end dates for historical data
2. **Choose Target Currency**: Select which currency to predict
3. **View Results**: See model performance metrics and visualizations
4. **Future Predictions**: Use the slider to predict rates for upcoming days

## 📁 Project Structure

```
currency_prediction/
├── app.py                 # Main Streamlit application
├── requirements.txt       # Python dependencies
├── README.md             # Project documentation
└── [future: models/]     # Directory for saved models
```

## 🔮 Future Enhancements

- [ ] Add more currency pairs
- [ ] Implement LSTM neural networks for time series
- [ ] Add real-time prediction API
- [ ] Database integration for historical storage
- [ ] Advanced technical indicators
- [ ] Model comparison dashboard
- [ ] Export predictions to CSV/Excel
- [ ] Docker containerization

## 🤝 Contributing

Contributions are welcome! Please feel free to submit a Pull Request. For major changes, please open an issue first to discuss what you would like to change.

## 🐛 Bug Reports

If you find any bugs or issues, please open an issue on GitHub with:
- Steps to reproduce
- Expected behavior
- Actual behavior
- Screenshots (if applicable)

## 📄 License

This project is open source and available under the [MIT License](LICENSE).

## 👥 Contact

For questions or suggestions, please reach out to:
- GitHub Issues: [Create an issue](https://github.com/Tahha2003/Currency-Prediction-System/issues)
- Email: tahhaaleem@gmail.com

## 🙏 Acknowledgments

- Yahoo Finance for providing free financial data
- Streamlit for the amazing web framework
- scikit-learn for machine learning capabilities
