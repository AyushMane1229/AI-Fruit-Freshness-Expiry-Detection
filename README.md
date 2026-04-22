# 🍎 AI-Fruit-Freshness-Expiry-Detection

An AI-based web application that detects fruit freshness and predicts expiry duration using Deep Learning (CNN) and Flask.

This system classifies fruits as Fresh or Rotten and provides:
- Freshness Score
- Grade (A+, A, B, Reject)
- Estimated Expiry Period
- Confidence Score
- Visualization Dashboard

---

## 🚀 Features

✅ Fruit Classification (Apple, Banana, Orange)  
✅ Fresh / Rotten Detection  
✅ Expiry Prediction Logic  
✅ Freshness Scoring System  
✅ Interactive Web Interface  
✅ Visualization Report  
✅ Secure Login System  

---

## 🧠 Tech Stack

**Backend**
- Python 3.10
- Flask
- TensorFlow (CNN Model)
- NumPy
- OpenCV
- h5py

**Frontend**
- HTML5
- CSS3 (Glassmorphism UI)

**Data Science (Training)**
- Pandas
- Matplotlib
- Seaborn
- SciPy
- ipywidgets

---

## 📂 Project Structure

AI-Fruit-Freshness-Expiry-Detection/
│
├── app.py
├── requirements.txt
├── requirements-dev.txt
├── README.md
├── fruit_freshness_model_training.ipynb
│
├── templates/
│   ├── login.html
│   ├── dashboard.html
│   ├── result.html
│   └── visualization.html
│
├── static/
│   ├── css/
│   │   └── style.css
│   └── images/
│       └── bg.jpg
│
└── screenshots/
    ├── login.png
    ├── dashboard.png
    ├── result.png
    ├── visualization.png
    └── visualization1.png


## 🖼️ Screenshots

![Login Page](screenshots/login.png)
![Dashboard](screenshots/dashboard.png)
![Prediction Result](screenshots/result.png)
![Visualization](screenshots/visualization.png)
---

## ⚙ Installation & Setup

### 1️⃣ Clone Repository

```bash
git clone https://github.com/AyushMane1229/AI-Fruit-Freshness-Expiry-Detection.git
cd Fruit-Freshness-Detection


2️⃣ Create Virtual Environment

python -m venv venv
venv\Scripts\activate   # Windows

3️⃣ Install Dependencies

For Deployment:
pip install -r requirements.txt

For Training Notebook:
pip install -r requirements-dev.txt

4️⃣ Run Application

python app.py

Open in browser:
http://127.0.0.1:5000/


📊 Model Details
Model Type: Convolutional Neural Network (CNN)
Input Size: 224x224
Classes:
Fresh Apple
Fresh Banana
Fresh Orange
Rotten Apple
Rotten Banana
Rotten Orange


📈 Freshness & Expiry Logic
The system calculates:
Freshness Score (0–100)
Grade Classification:
Grade A+
Grade A
Grade B
Reject
Estimated Expiry Duration (Based on fruit type & confidence)

🔐 Login Credentials (Demo)
Username: admin
Password: 123

⚠️ Note

The trained .h5 model file may not be uploaded due to GitHub file size limitations.
You can retrain the model using the provided notebook.

🎯 Future Improvements
Mobile App Integration
Real-time Camera Detection
Cloud Deployment
Firebase Storage Integration
ONNX / TFLite Conversion


👨‍💻 Author

Developed as part of an AI-based academic project.

🤝 Contributions

Contributions to the AI-Fruit-Freshness-Expiry-Detection project are welcome! To contribute, follow these steps:

   1. Fork the repository.

   2. Create a new branch (git checkout -b feature/your-feature).

   3. Make your changes and commit them (git commit -am 'Add new feature').

   4. Push to the branch (git push origin feature/your-feature).

   5. Create a new Pull Request




