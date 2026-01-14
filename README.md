# 🧠 Sentiment Analysis Web App

A simple, real-time web application that analyzes the sentiment of user text. Built using **Python**, **Streamlit**, and **TextBlob** for Natural Language Processing.

## 🚀 Demo
**<img width="1366" height="647" alt="Demo" src="https://github.com/user-attachments/assets/f9829449-2550-4bb1-93b4-f38abbd94aec" />**


## 🧐 What it does
This application takes a sentence entered by the user and processes it using NLP techniques to determine the emotional tone. It returns:
* **Sentiment Label:** Positive, Negative, or Neutral.
* **Polarity Score:** A detailed float value between -1.0 and 1.0.
* **Visual Feedback:** Dynamic colors and emojis based on the result.

## 🛠️ Tech Stack
* **Language:** Python 3.x
* **Frontend:** Streamlit
* **NLP Engine:** TextBlob

## 💻 How to Run Locally

1.  **Clone the repository**
    ```bash
    git clone [https://github.com/your-username/sentiment-app.git](https://github.com/your-username/sentiment-app.git)
    cd sentiment-app
    ```

2.  **Create a virtual environment (Optional but recommended)**
    ```bash
    python -m venv venv
    # Windows
    venv\Scripts\activate
    # Mac/Linux
    source venv/bin/activate
    ```

3.  **Install dependencies**
    ```bash
    pip install streamlit textblob
    ```

4.  **Run the app**
    ```bash
    streamlit run app.py
    ```
