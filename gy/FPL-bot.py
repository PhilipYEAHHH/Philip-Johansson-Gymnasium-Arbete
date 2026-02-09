import json
from urllib.request import urlopen, Request

API_URL = "https://fantasy.premierleague.com/api/bootstrap-static/"

def ta_data():
    req = Request(API_URL, headers={"User-Agent": "python"})
    with urlopen(req, timeout=10) as r:
        return json.load(r)

def score(p):
    return (
        float(p.get("total_points") or 0) * 1.5 +
        float(p.get("xGI") or 0) * 3 +
        float(p.get("form") or 0) * 2 +
        float(p.get("ict_index") or 0) * 0.5
    )

def main():
    data = ta_data()

    teams = {t["id"]: t["name"] for t in data["teams"]}
    positions = {p["id"]: p["singular_name_short"] for p in data["element_types"]}

    spelare = sorted(
        [
            {
                "name": f'{p["first_name"]} {p["second_name"]}',
                "team": teams[p["team"]],
                "pos": positions[p["element_type"]],
                "price": p["now_cost"] / 10,
                "points": p["total_points"],
                "score": round(score(p), 2),
            }
            for p in data["elements"]
        ],
        key=lambda x: x["score"],
        reverse=True,
    )


    for i, p in enumerate(spelare[:751], 1):
        print(
            f"{i:2}. {p['name']:25s}  {p['team']:20s}  {p['pos']:3s}  "
            f"£{p['price']:.1f}  pts={p['points']:3d}  score={p['score']:6.2f}"
        )

if __name__ == "__main__":
    main()