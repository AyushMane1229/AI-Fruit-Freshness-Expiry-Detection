from flask import Flask, render_template, request, redirect, url_for, session, flash
import tensorflow as tf
import numpy as np
import cv2
import base64
import os

app = Flask(__name__)
app.secret_key = "super_secret_fruit_key"

# -------------------------------------------------
# CONFIG
# -------------------------------------------------
USERNAME = "admin"
PASSWORD = "123"
MODEL_PATH = "fruit_freshness_model.h5"

# Store latest results in server memory (NOT session)
LATEST_RESULTS = []

# -------------------------------------------------
# LOAD MODEL
# -------------------------------------------------
if os.path.exists(MODEL_PATH):
    model = tf.keras.models.load_model(MODEL_PATH)
    print("✅ Model Loaded Successfully")
else:
    model = None
    print("⚠️ Model file not found.")

class_names = [
    "freshapple", "freshbanana", "freshorange",
    "rottenapple", "rottenbanana", "rottenorange"
]

# -------------------------------------------------
# ANALYSIS FUNCTION (ADVANCED VERSION)
# -------------------------------------------------
def analyze_fruit(label, confidence):

    base_score = confidence * 100
    fruit_type = ""

    if "apple" in label:
        fruit_type = "apple"
    elif "banana" in label:
        fruit_type = "banana"
    elif "orange" in label:
        fruit_type = "orange"

    # -----------------------
    # Rotten Logic
    # -----------------------
    if "rotten" in label:

        if base_score >= 95:
            score = 5 + (100 - base_score) * 0.5
        elif base_score >= 80:
            score = 10 + (95 - base_score) * 0.6
        elif base_score >= 50:
            score = 20 + (80 - base_score) * 0.5
        else:
            score = 35 + (50 - base_score) * 0.3

        score = int(max(5, min(score, 50)))

        color = "#ff3d00"
        grade = "REJECT"

        if score <= 10:
            expiry = "Discard Immediately"
        elif score <= 25:
            expiry = "Not Safe for Consumption"
        else:
            expiry = "Use for Compost"

    # -----------------------
    # Fresh Logic
    # -----------------------
    else:
        score = max(base_score, 75)

        if score >= 90:
            color = "#00e676"
            grade = "Grade A+"
        elif score >= 80:
            color = "#76ff03"
            grade = "Grade A"
        else:
            color = "#ffea00"
            grade = "Grade B"

        if fruit_type == "banana":
            if score >= 90:
                expiry = "5-7 Days"
            elif score >= 80:
                expiry = "3-4 Days"
            else:
                expiry = "1-2 Days (Eat Soon)"

        elif fruit_type == "apple":
            if score >= 90:
                expiry = "3-4 Weeks"
            elif score >= 80:
                expiry = "2-3 Weeks"
            else:
                expiry = "1 Week"

        elif fruit_type == "orange":
            if score >= 90:
                expiry = "2-3 Weeks"
            elif score >= 80:
                expiry = "1-2 Weeks"
            else:
                expiry = "3-5 Days"

        else:
            expiry = "Consumed within 3 days"

    return int(score), grade, expiry, color


# -------------------------------------------------
# ROUTES
# -------------------------------------------------

@app.route("/")
def login_page():
    return render_template("login.html")


@app.route("/login", methods=["POST"])
def login():
    if request.form.get("username") == USERNAME and request.form.get("password") == PASSWORD:
        session["user"] = USERNAME
        return redirect(url_for("dashboard"))
    flash("⛔ Invalid Credentials")
    return redirect(url_for("login_page"))



@app.route("/dashboard")
def dashboard():
    if "user" not in session:
        return redirect(url_for("login_page"))
    return render_template("dashboard.html")


# -------------------------------------------------
# PREDICT (BACK BUTTON SAFE VERSION)
# -------------------------------------------------
@app.route("/predict", methods=["GET", "POST"])
def predict():
    global LATEST_RESULTS

    if "user" not in session:
        return redirect(url_for("login_page"))

    if not model:
        return "Model not loaded", 500

    # Back button
    if request.method == "GET":
        if LATEST_RESULTS:
            return render_template("result.html", results=LATEST_RESULTS)
        else:
            return redirect(url_for("dashboard"))

    # Upload
    files = request.files.getlist("images")
    results = []

    stats = {
        "total_fruits": 0,
        "total_fresh": 0,
        "total_rotten": 0,
        "apple": {"fresh": 0, "A+": 0, "A": 0, "B": 0, "rotten": 0},
        "banana": {"fresh": 0, "A+": 0, "A": 0, "B": 0, "rotten": 0},
        "orange": {"fresh": 0, "A+": 0, "A": 0, "B": 0, "rotten": 0}
    }

    for file in files:
        if file.filename == '':
            continue

        stats["total_fruits"] += 1

        img_bytes = file.read()
        nparr = np.frombuffer(img_bytes, np.uint8)
        img = cv2.imdecode(nparr, cv2.IMREAD_COLOR)

        img_rgb = cv2.cvtColor(img, cv2.COLOR_BGR2RGB)
        img_resized = cv2.resize(img_rgb, (224, 224))
        img_norm = img_resized.astype("float32") / 255.0
        img_input = np.expand_dims(img_norm, axis=0)

        preds = model.predict(img_input, verbose=0)
        idx = np.argmax(preds)
        confidence = float(np.max(preds))
        raw_label = class_names[idx]

        freshness, grade, expiry, color = analyze_fruit(raw_label, confidence)

        clean_label = raw_label.replace("fresh", "Fresh ").replace("rotten", "Rotten ").title()

        # Update stats
        fruit_cat = ""
        if "Apple" in clean_label:
            fruit_cat = "apple"
        elif "Banana" in clean_label:
            fruit_cat = "banana"
        elif "Orange" in clean_label:
            fruit_cat = "orange"

        if grade == "REJECT":
            stats["total_rotten"] += 1
            if fruit_cat:
                stats[fruit_cat]["rotten"] += 1
        else:
            stats["total_fresh"] += 1
            if fruit_cat:
                stats[fruit_cat]["fresh"] += 1
                if grade == "Grade A+":
                    stats[fruit_cat]["A+"] += 1
                elif grade == "Grade A":
                    stats[fruit_cat]["A"] += 1
                elif grade == "Grade B":
                    stats[fruit_cat]["B"] += 1

        _, buffer = cv2.imencode('.png', img)
        img_base64 = base64.b64encode(buffer).decode('utf-8')

        results.append({
            "image": img_base64,
            "label": clean_label,
            "conf": round(confidence * 100, 1),
            "freshness": freshness,
            "grade": grade,
            "days": expiry,
            "color": color
        })

    # Save only stats in session (small data)
    session["latest_stats"] = stats

    # Save images in server memory
    LATEST_RESULTS = results

    return render_template("result.html", results=results)


@app.route("/visualization")
def visualization():
    if "user" not in session:
        return redirect(url_for("login_page"))

    stats = session.get("latest_stats", {
        "total_fruits": 0,
        "total_fresh": 0,
        "total_rotten": 0,
        "apple": {"fresh": 0, "A+": 0, "A": 0, "B": 0, "rotten": 0},
        "banana": {"fresh": 0, "A+": 0, "A": 0, "B": 0, "rotten": 0},
        "orange": {"fresh": 0, "A+": 0, "A": 0, "B": 0, "rotten": 0}
    })

    return render_template("visualization.html", stats=stats)


@app.route("/logout")
def logout():
    session.clear()
    return redirect(url_for("login_page"))


if __name__ == "__main__":
    app.run(debug=True)