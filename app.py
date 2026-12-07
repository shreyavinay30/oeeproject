from flask import Flask, render_template, request

app = Flask(__name__)

@app.route("/", methods=["GET", "POST"])
def home():

    data = {
        "status": "Running",
        "total": 700,
        "good": 665,
        "defective": 35,
        "planned_time": 480,
        "downtime": 60,
        "ideal_cycle": 0.5
    }

    if request.method == "POST":
        data["status"] = request.form["status"]
        data["total"] = int(request.form["total"])
        data["good"] = int(request.form["good"])
        data["defective"] = int(request.form["defective"])
        data["planned_time"] = float(request.form["planned_time"])
        data["downtime"] = float(request.form["downtime"])
        data["ideal_cycle"] = float(request.form["ideal_cycle"])

    operating_time = data["planned_time"] - data["downtime"]

    availability = (
        operating_time / data["planned_time"] * 100
    )

    performance = (
        data["ideal_cycle"] * data["total"] /
        operating_time * 100
        if operating_time > 0 else 0
    )

    quality = (
        data["good"] / data["total"] * 100
        if data["total"] > 0 else 0
    )

    performance = min(performance, 100)

    oee = availability * performance * quality / 10000

    results = {
        "operating_time": round(operating_time, 2),
        "availability": round(availability, 2),
        "performance": round(performance, 2),
        "quality": round(quality, 2),
        "oee": round(oee, 2)
    }

    return render_template(
        "index.html",
        data=data,
        results=results
    )


if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000, debug=False)

