# 📨 Spam Detector

This project is a **Spam Detection Application** built with **Python**, using **Naive Bayes (MultinomialNB)** for text classification.

---

## 🚀 Features
- Train a **Naive Bayes model** on labeled email data (`emails.csv`).
- Detect if a given text/email is **Spam** or **Not Spam**.
- Load and process entire `.csv` or `.txt` files with email content.
- View detection **history** in a separate window.
- Debug mode to display:
  - Top most frequent spam-related words.
  - Model accuracy on the dataset.
- Save all checks into `email_log.csv`.

## 🛠 Requirements
Install dependencies before running the app:
```bash
pip install numpy pandas scikit-learn customtkinter