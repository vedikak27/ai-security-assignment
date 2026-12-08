"""Q2: Fetch student test scores from an API, compute the average, plot a bar chart.
Set SCORES_API_URL to any endpoint returning [{"name": "...", "score": 87}, ...].
Falls back to sample data when the API is unreachable."""
import os
import requests
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt

SCORES_API_URL = os.getenv("SCORES_API_URL", "https://example.com/api/scores")
SAMPLE = [{"name": n, "score": s} for n, s in
          [("Asha", 88), ("Ravi", 72), ("Meera", 95), ("Kiran", 64), ("Sana", 81), ("Dev", 77)]]

def fetch_scores():
    try:
        r = requests.get(SCORES_API_URL, timeout=10)
        r.raise_for_status()
        return r.json()
    except (requests.RequestException, ValueError) as e:
        print(f"[warn] API unavailable ({e}); using sample data")
        return SAMPLE

def main():
    data = fetch_scores()
    names = [d["name"] for d in data]
    scores = [d["score"] for d in data]
    avg = sum(scores) / len(scores)
    print(f"Students: {len(scores)} | Average score: {avg:.2f}")

    fig, ax = plt.subplots(figsize=(8, 5))
    bars = ax.bar(names, scores, color="#4C72B0")
    ax.axhline(avg, color="red", linestyle="--", label=f"Average = {avg:.1f}")
    ax.bar_label(bars, padding=2)
    ax.set_xlabel("Student"); ax.set_ylabel("Test score"); ax.set_ylim(0, 105)
    ax.set_title("Student Test Scores"); ax.legend()
    fig.tight_layout(); fig.savefig("scores_chart.png", dpi=150)
    print("Saved scores_chart.png")

if __name__ == "__main__":
    main()
