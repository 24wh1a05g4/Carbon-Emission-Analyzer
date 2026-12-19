from flask import Flask, request, jsonify, send_from_directory
from flask_cors import CORS

app = Flask(__name__)
CORS(app)

# Serve frontend
@app.route('/')
def home():
    return send_from_directory('../', 'index.html')

@app.route('/script.js')
def js():
    return send_from_directory('../', 'script.js')

@app.route('/style.css')
def css():
    return send_from_directory('../', 'style.css')


@app.route('/predict', methods=['POST'])
def predict():
    data = request.json

    distance = float(data.get("distance", 0))
    diet = data.get("diet", "")
    transport = data.get("transport", "")
    weight = float(data.get("weight", 0))

    score = distance * 2 + weight * 0.5

    if transport == "car":
        score += 200
    elif transport == "bike":
        score += 120
    elif transport == "public":
        score += 80
    else:
        score += 10

    if diet == "non-vegetarian":
        score += 150
    elif diet == "mixed":
        score += 80
    else:
        score += 20

    # Levels + tips
    if score < 300:
        level = "LOW"
        tip = "🌟 Keep going! Your lifestyle is eco-friendly."
    elif score < 700:
        level = "MEDIUM"
        tip = "⚠ Try reducing travel and energy usage."
    else:
        level = "HIGH"
        tip = "💡 Use public transport\n💡 Reduce electricity usage\n💡 Consider plant-based diet"
    return jsonify({
        "carbon": round(score, 2),
        "level": level,
        "tip": tip
    })


if __name__ == "__main__":
    app.run(debug=True)