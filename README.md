

\# 🛡️ JobShield AI – Intelligent Fake Job Detection System



\### Detect Fake Jobs. Protect Your Future.



\## 📌 Project Overview



JobShield AI is an intelligent web-based application developed using Machine Learning and Natural Language Processing (NLP) to identify potentially fraudulent job postings and promote safer online recruitment.



With the increasing number of online employment scams, job seekers face significant risks such as financial fraud, identity theft and misleading employment opportunities.



JobShield AI addresses this real-world problem by analyzing job posting content and classifying it as likely genuine or potentially fraudulent.



The system evaluates three Machine Learning algorithms using a dataset of 17,880 job postings. The selected Support Vector Machine (SVM) model achieved 97.95% accuracy and a 77.51% F1 score on the project's evaluation dataset.



\## 🎯 Project Objectives



\- Identify potentially fraudulent job postings.

\- Promote safer online job searching.

\- Apply Machine Learning and NLP to real-world problems.

\- Compare and evaluate multiple classification algorithms.

\- Develop an intelligent and user-friendly web application.

\- Improve awareness of online recruitment fraud.



\## ✨ Key Features



\- AI-powered fake job detection

\- Real-time fraud risk prediction

\- Professional dark-themed web interface

\- NLP-based text analysis

\- Interactive model analytics dashboard

\- Machine Learning performance comparison

\- Confusion matrix visualization

\- Interactive job verification checklist

\- Cybercrime reporting and safety guidance



\## 🛠️ Technologies Used



\- Python

\- Machine Learning

\- Natural Language Processing (NLP)

\- Scikit-learn

\- Pandas

\- NumPy

\- Matplotlib

\- Seaborn

\- Streamlit

\- Google Colab

\- Joblib



\## 📁 Dataset



Real or Fake Job Posting Prediction Dataset.



| Dataset Information | Records |

|---|---:|

| Original Dataset | 17,880 |

| Cleaned Dataset | 15,872 |

| Training Dataset | 12,697 |

| Testing Dataset | 3,175 |



Dataset Source:

https://www.kaggle.com/datasets/shivamb/real-or-fake-fake-jobposting-prediction



\## 🤖 Machine Learning Methodology



1\. Dataset collection

2\. Data cleaning and preprocessing

3\. Exploratory data analysis

4\. TF-IDF feature extraction

5\. Training and testing split

6\. Machine Learning model training

7\. Performance evaluation

8\. Model selection

9\. Web application development

10\. Model integration and testing



\## 📊 Model Performance



| Model | Accuracy | Precision | Recall | F1 Score |

|---|---:|---:|---:|---:|

| Support Vector Machine | 97.95% | 76.71% | 78.32% | 77.51% |

| Logistic Regression | 96.35% | 56.28% | 84.62% | 67.60% |

| Naive Bayes | 95.46% | 48.98% | 16.78% | 25.00% |



\### 🏆 Selected Model: Support Vector Machine



SVM was selected because it achieved the highest F1 score among the three evaluated models.



\## 📈 Model Evaluation



!\[Model Analytics](JobShield\_Model\_Analytics.png)



\## ⚙️ System Workflow



Job Posting Input

→ Text Preprocessing

→ TF-IDF Feature Extraction

→ SVM Classification

→ Fraud Risk Prediction



The application provides two possible prediction results:



\- Likely Genuine Job – Low Risk

\- Potentially Fake Job – High Risk



\## 💻 Application Modules



\### 🏠 Home



Allows users to enter job posting details and receive an AI-based fraud risk prediction.



\### 📊 Model Analytics



Displays model accuracy, precision, recall, F1 score, performance comparison charts and confusion matrix results.



\### 🔒 Safety Tips



Provides recruitment fraud warning signs, safety recommendations, an interactive verification checklist and cybercrime reporting information.



\### ℹ️ About



Provides information about the project, its purpose and the technologies used.



\## 🚀 Installation and Execution



Install the required dependencies:



&#x20;   pip install -r requirements.txt



Run the Streamlit application:



&#x20;   python -m streamlit run app.py



Open the application in your browser:



&#x20;   http://localhost:8501



\## 📂 Project Structure



\- app.py – Streamlit web application

\- JobShield\_AI.ipynb – Machine Learning training notebook

\- jobshield\_model.pkl – Trained SVM model

\- jobshield\_vectorizer.pkl – TF-IDF vectorizer

\- model\_performance.csv – Model evaluation results

\- JobShield\_Model\_Analytics.png – Evaluation visualizations

\- requirements.txt – Project dependencies

\- README.md – Project documentation

\- .streamlit/config.toml – Website theme configuration



\## 📚 Model Training



Download the dataset from Kaggle and upload

fake\_job\_postings.csv to Google Colab before

executing the training notebook.



\## 🌍 Real-World Impact



JobShield AI demonstrates how Artificial Intelligence can address real-world cybersecurity and recruitment challenges.



The application aims to empower job seekers to recognize suspicious employment opportunities, make informed decisions and reduce their exposure to online recruitment fraud.



\## ⚠️ Limitations



\- Predictions are risk assessments, not guarantees of job authenticity.

\- The dataset contains significantly fewer fake jobs than genuine jobs.

\- The test dataset was also used for model selection.

\- The model may not identify every fraudulent job posting.

\- The company name field is not used in prediction.

\- Training uses additional text fields, so users should include complete job details in the description.

\- Independent employer verification is recommended.



\## 🔮 Future Enhancements



\- Automatic company verification

\- Multilingual job posting analysis

\- Job posting URL analysis

\- Larger and more diverse training datasets

\- Improved fraud detection performance

\- Online cloud deployment

\- Integration with recruitment platforms



\## 🎓 Academic Project



\*\*Project Title:\*\* JobShield AI – Intelligent Fake Job Detection System



\*\*Project Type:\*\* Machine Learning Final Project



\*\*Domain:\*\* Artificial Intelligence, Machine Learning, NLP and Cybersecurity



\## 📝 Conclusion



JobShield AI combines Machine Learning, Natural Language Processing and web application development to provide a practical solution for identifying potentially fraudulent job postings.



The project demonstrates the complete Machine Learning workflow, from data preprocessing and model training to evaluation and real-world application integration.



\---



\### 🛡️ JobShield AI



\*\*Smarter Job Search. Safer Future.\*\*



