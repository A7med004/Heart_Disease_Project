# Heart Disease Prediction Project

A comprehensive machine learning project for predicting heart disease using various algorithms and techniques including PCA analysis, feature selection, and hyperparameter tuning.

## 📁 Project Structure

```
Heart_Disease_Project/
├── data/
│   └── heart_disease.csv
├── notebooks/
│   ├── 01_data_preprocessing.ipynb
│   ├── 02_pca_analysis.ipynb
│   ├── 03_feature_selection.ipynb
│   ├── 04_supervised_learning.ipynb
│   ├── 05_unsupervised_learning.ipynb
│   └── 06_hyperparameter_tuning.ipynb
├── models/
│   └── final_model.pkl
├── ui/
│   └── app.py (Streamlit UI)
├── deployment/
│   └── ngrok_setup.txt
├── results/
│   └── evaluation_metrics.txt
├── README.md
├── requirements.txt
└── .gitignore
```

## 🚀 Quick Start

### 1. Clone the Repository
```bash
git clone <repository-url>
cd Heart_Disease_Project
```

### 2. Install Dependencies
```bash
pip install -r requirements.txt
```

### 3. Run the Application
```bash
streamlit run ui/app.py
```

### 4. Access the App
Open your browser and go to `http://localhost:8501`

## 📊 Dataset

The project uses the Heart Disease dataset from UCI Machine Learning Repository. The dataset contains 13 attributes related to heart disease prediction:

- **age**: Age in years
- **sex**: Gender (1 = male, 0 = female)
- **cp**: Chest pain type (1-4)
- **trestbps**: Resting blood pressure
- **chol**: Serum cholesterol
- **fbs**: Fasting blood sugar > 120 mg/dl
- **restecg**: Resting electrocardiographic results
- **thalach**: Maximum heart rate achieved
- **exang**: Exercise induced angina
- **oldpeak**: ST depression induced by exercise
- **slope**: Slope of peak exercise ST segment
- **ca**: Number of major vessels colored by fluoroscopy
- **thal**: Thalassemia type

## 🔬 Analysis Notebooks

### 1. Data Preprocessing (`01_data_preprocessing.ipynb`)
- Data loading and exploration
- Missing value analysis
- Data cleaning and transformation
- Feature engineering

### 2. PCA Analysis (`02_pca_analysis.ipynb`)
- Principal Component Analysis
- Dimensionality reduction
- Variance explained analysis
- Component visualization

### 3. Feature Selection (`03_feature_selection.ipynb`)
- Feature importance analysis
- Correlation analysis
- Feature selection techniques
- Model performance comparison

### 4. Supervised Learning (`04_supervised_learning.ipynb`)
- Logistic Regression
- Decision Tree
- Random Forest
- Support Vector Machine
- Model evaluation and comparison

### 5. Unsupervised Learning (`05_unsupervised_learning.ipynb`)
- K-Means Clustering
- Hierarchical Clustering
- Cluster analysis and visualization

### 6. Hyperparameter Tuning (`06_hyperparameter_tuning.ipynb`)
- Grid Search
- Random Search
- Model optimization
- Final model selection

## 🤖 Models

The project includes several machine learning models:

- **Logistic Regression**: Accuracy: 90.16%, AUC: 92.56%
- **Decision Tree**: Accuracy: 85.25%, AUC: 85.29%
- **Random Forest**: Accuracy: 88.52%, AUC: 94.29%
- **SVM**: Accuracy: 90.16%, AUC: 94.18%

The final model (Logistic Regression) was selected based on its high accuracy and AUC score.

## 🎯 Features

- **Interactive Web Interface**: User-friendly Streamlit app
- **Real-time Prediction**: Instant heart disease risk assessment
- **Comprehensive Analysis**: Multiple ML algorithms and techniques
- **Deployment Ready**: Includes ngrok setup for public access
- **Well Documented**: Detailed notebooks and documentation

## 🛠️ Technologies Used

- **Python 3.8+**
- **Streamlit**: Web application framework
- **Scikit-learn**: Machine learning library
- **Pandas**: Data manipulation
- **NumPy**: Numerical computing
- **Matplotlib/Seaborn**: Data visualization
- **Jupyter Notebooks**: Interactive analysis

## 📈 Results

The model achieves:
- **Accuracy**: 90.16%
- **AUC Score**: 92.56%
- **Precision**: 91% (Class 1)
- **Recall**: 91% (Class 1)
- **F1-Score**: 91% (Class 1)

## 🚀 Deployment

### Local Deployment
```bash
streamlit run ui/app.py
```

### Public Deployment (using ngrok)
1. Install ngrok: https://ngrok.com/download
2. Get your authtoken from ngrok dashboard
3. Run: `ngrok config add-authtoken YOUR_AUTHTOKEN`
4. Start the app: `streamlit run ui/app.py`
5. In another terminal: `ngrok http 8501`
6. Use the provided ngrok URL

See `deployment/ngrok_setup.txt` for detailed instructions.

## 📝 Usage

1. **Input Health Data**: Enter your health information in the web interface
2. **Get Prediction**: Click "Predict" to see your heart disease risk
3. **Interpret Results**: 
   - Green: Low risk of heart disease
   - Red: High risk - consult a healthcare professional

## ⚠️ Disclaimer

This application is for educational and research purposes only. It should not be used as a substitute for professional medical advice, diagnosis, or treatment. Always consult with qualified healthcare professionals for medical concerns.

## 🤝 Contributing

1. Fork the repository
2. Create a feature branch
3. Make your changes
4. Submit a pull request

## 📄 License

This project is open source and available under the [MIT License](LICENSE).

## 📞 Contact

For questions or support, please open an issue in the repository.

---

**Note**: This project demonstrates various machine learning techniques for heart disease prediction. The models are trained on a specific dataset and may not generalize to all populations or medical conditions.

#Sprints

