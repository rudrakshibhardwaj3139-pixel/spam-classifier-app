# 📩 SMS Spam Classifier Web App

A lightweight web demo built with **Gradio** and **Scikit-Learn** that classifies text messages as either **Spam** or **Ham (Legitimate)** in real time.

🔗 **Live App Link:** [https://huggingface.co/spaces/RudrakshiBhardwaj/sms-spam-classifier](https://huggingface.co/spaces/RudrakshiBhardwaj/sms-spam-classifier)

---

## 📋 Model Card

### 1. Model Purpose
This application demonstrates a supervised Natural Language Processing (NLP) pipeline using **TF-IDF (Term Frequency-Inverse Document Frequency)** vectorization paired with a **Logistic Regression** classifier. It is designed for educational and demonstration purposes to filter unsolicited promotional or fraudulent SMS messages.

### 2. Training Data
- **Dataset:** SMS Spam Collection Dataset (UCI / Kaggle SMS Spam Collection).
- **Classes:** Binary classification — `Ham` (legitimate personal/transactional messages) and `Spam` (unsolicited advertisements, phishing attempts, prize scams).
- **Preprocessing:** Text normalization and TF-IDF feature extraction (`tfidf_vectorizer.pkl`).

### 3. Evaluation Metrics
- **Accuracy:** 97.5%
- **Precision (Spam):** 98.0%
- **Recall (Spam):** 85.0%
- **F1-Score (Spam):** 91.0%

### 4. Known Limitations
1. **Language & Slang Restriction:** The model was trained primarily on standard English SMS data. It performs poorly on non-English messages, code-mixed languages (e.g., Hinglish), and modern internet slang or emojis.
2. **Short & Context-Dependent Messages:** Because TF-IDF relies on word frequency without deep semantic understanding, very short messages (e.g., *"Call me now"*) or cleverly worded modern phishing attempts that avoid classic spam keywords ("FREE", "WINNER", "URGENT") may be misclassified as Ham.
3. **Class Imbalance Bias:** Because legitimate messages (`Ham`) make up the majority (~87%) of standard SMS datasets, the model may occasionally lean toward predicting `Ham` on ambiguous messages.

### 5. Out-of-Scope & Where It Should NOT Be Used
- **Production Enterprise Security:** Do not use this model as a standalone security filter for corporate email gateways, banking fraud detection, or critical telecommunications infrastructure.
- **High-Stakes Legal or Financial Filtering:** False negatives could expose users to financial phishing, while false positives could block critical one-time passwords (OTPs) or medical alerts.

---

## 📸 Screenshots

### Valid Input (Spam & Ham Classification)
![Valid Input](valid%20input%20task%205.png)

### Invalid Input Handling
![Invalid Input](invalid%20input%20task%205.png)

---

## 🚀 How to Run Locally

1. Clone this repository:
   ```bash
   git clone [https://github.com/rudrakshibhardwaj3139-pixel/spam-classifier-app.git](https://github.com/rudrakshibhardwaj3139-pixel/spam-classifier-app.git)
   cd spam-classifier-app
