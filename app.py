from flask import Flask, render_template, request, jsonify
from page_replacement import simulate_page_replacement
from disk_scheduling import simulate_disk_scheduling

app = Flask(__name__)

@app.route("/")
def home():
    return render_template("index.html")

@app.route("/api/page-replacement", methods=["POST"])
def page_replacement():
    data = request.get_json(force=True)
    try:
        pages = [int(x.strip()) for x in data["pages"].split(",") if x.strip()]
        frames = int(data["frames"])
        algorithm = data["algorithm"].upper()
        if not pages or frames < 1:
            raise ValueError("Enter at least one page and a frame count greater than zero.")
        if algorithm not in {"FIFO", "LRU", "OPTIMAL"}:
            raise ValueError("Choose FIFO, LRU, or OPTIMAL.")
        return jsonify(simulate_page_replacement(pages, frames, algorithm))
    except (KeyError, ValueError) as exc:
        return jsonify({"error": str(exc)}), 400

@app.route("/api/disk-scheduling", methods=["POST"])
def disk_scheduling():
    data = request.get_json(force=True)
    try:
        queue = [int(x.strip()) for x in data["queue"].split(",") if x.strip()]
        head = int(data["head"])
        maximum = int(data["max_cylinder"])
        direction = data.get("direction", "right").lower()
        algorithm = data["algorithm"].upper()
        if not queue or maximum < 1 or not 0 <= head <= maximum:
            raise ValueError("Enter requests and a valid head position between 0 and the maximum cylinder.")
        if any(x < 0 or x > maximum for x in queue):
            raise ValueError("Every disk request must be between 0 and the maximum cylinder.")
        if algorithm not in {"FCFS", "SSTF", "SCAN", "C-SCAN"}:
            raise ValueError("Choose FCFS, SSTF, SCAN, or C-SCAN.")
        if direction not in {"left", "right"}:
            raise ValueError("Direction must be left or right.")
        return jsonify(simulate_disk_scheduling(queue, head, maximum, algorithm, direction))
    except (KeyError, ValueError) as exc:
        return jsonify({"error": str(exc)}), 400

if __name__ == "__main__":
    app.run(debug=True)
