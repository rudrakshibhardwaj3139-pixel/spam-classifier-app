import gradio as gr
import joblib
import os

MODEL_PATH = "spam_lr_model.pkl"
VECTORIZER_PATH = "tfidf_vectorizer.pkl"

if not os.path.exists(MODEL_PATH) or not os.path.exists(VECTORIZER_PATH):
    raise FileNotFoundError(
        "Model or vectorizer file not found. Make sure 'spam_lr_model.pkl' "
        "and 'tfidf_vectorizer.pkl' are in the same directory as app.py."
    )

model = joblib.load(MODEL_PATH)
vectorizer = joblib.load(VECTORIZER_PATH)


def predict_spam(message):
    # 1. Check for empty or whitespace-only input
    if not message or not isinstance(message, str) or not message.strip():
        return "⚠️ Invalid Input: Please enter a non-empty text message."

    cleaned_text = message.strip()

    # 2. Check for inputs without any letters (e.g., only numbers or symbols)
    if not any(char.isalpha() for char in cleaned_text):
        return "⚠️ Invalid Input: Please enter a valid message containing words/letters (not just numbers or symbols)."

    # 3. Check for overly short inputs
    if len(cleaned_text) < 3:
        return "⚠️ Invalid Input: Message is too short to classify reliably. Please enter at least 3 characters."

    try:
        features = vectorizer.transform([cleaned_text])
        prediction = model.predict(features)[0]
        probabilities = model.predict_proba(features)[0]

        if str(prediction).lower() in ["spam", "1"]:
            spam_prob = probabilities[1] * 100
            return f"🚨 SPAM (Confidence: {spam_prob:.2f}%)"
        else:
            ham_prob = probabilities[0] * 100
            return f"✅ HAM / Not Spam (Confidence: {ham_prob:.2f}%)"

    except Exception as e:
        return f"⚠️ An unexpected error occurred: {str(e)}"


demo = gr.Interface(
    fn=predict_spam,
    inputs=gr.Textbox(
        lines=4,
        placeholder="Type or paste an SMS or email message here...",
        label="Message Text"
    ),
    outputs=gr.Textbox(label="Prediction Result"),
    title="📩 SMS / Message Spam Classifier",
    description=(
        "Enter a text message below to check whether it is **Spam** or **Ham (Legitimate)** "
        "using a Logistic Regression model trained on TF-IDF features."
    ),
    examples=[
        ["Congratulations! You've won a $1,000 Walmart gift card. Click here to claim now!"],
        ["Hey, are we still meeting at 6 PM for dinner tonight?"],
        ["   "],
        ["1234567890"]
    ],
    flagging_mode="never"
)

if __name__ == "__main__":
    demo.launch(share=True)
