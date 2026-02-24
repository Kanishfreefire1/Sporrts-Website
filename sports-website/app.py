from flask import Flask, render_template
import requests

app = Flask(__name__)

# ================= HOME (MULTI SPORT) =================
@app.route("/")
def home():

    matches = [

        {
            "home": "Arsenal",
            "away": "Liverpool",
            "score": "2 - 1",
            "league": "Premier League",
            "sport": "Soccer",
            "status": "LIVE"
        },
        {
            "home": "Real Madrid",
            "away": "Barcelona",
            "score": "1 - 1",
            "league": "La Liga",
            "sport": "Soccer",
            "status": "LIVE"
        },
        {
            "home": "Mumbai Indians",
            "away": "CSK",
            "score": "178/4",
            "league": "IPL",
            "sport": "Cricket",
            "status": "LIVE"
        },
        {
            "home": "India",
            "away": "Australia",
            "score": "245/6",
            "league": "ODI",
            "sport": "Cricket",
            "status": "LIVE"
        },
        {
            "home": "Lakers",
            "away": "Warriors",
            "score": "102 - 99",
            "league": "NBA",
            "sport": "Basketball",
            "status": "LIVE"
        },
        {
            "home": "Celtics",
            "away": "Nets",
            "score": "89 - 91",
            "league": "NBA",
            "sport": "Basketball",
            "status": "LIVE"
        }

    ]

    sports = ["Soccer", "Cricket", "Basketball"]
    matches = []

    for sport in sports:

        url = f"https://www.thesportsdb.com/api/v1/json/3/livescore.php?s={sport}"

        try:
            response = requests.get(url, timeout=5)

            if response.status_code == 200 and response.text.strip():
                data = response.json()

                if data.get("events"):
                    for event in data["events"]:
                        matches.append({
                            "home": event.get("strHomeTeam"),
                            "away": event.get("strAwayTeam"),
                            "score": f"{event.get('intHomeScore') or 0} - {event.get('intAwayScore') or 0}",
                            "league": event.get("strLeague"),
                            "sport": sport,
                            "status": "LIVE"
                        })

        except Exception:
            pass

    # 👉 Fallback demo matches if less than 15
    demo_matches = [
        {"home": "Arsenal", "away": "Liverpool", "score": "2 - 1", "league": "Premier League", "sport": "Soccer"},
        {"home": "Real Madrid", "away": "Barcelona", "score": "1 - 1", "league": "La Liga", "sport": "Soccer"},
        {"home": "Juventus", "away": "Inter", "score": "0 - 0", "league": "Serie A", "sport": "Soccer"},
        {"home": "Mumbai Indians", "away": "CSK", "score": "178 - 165", "league": "IPL", "sport": "Cricket"},
        {"home": "RCB", "away": "KKR", "score": "160 - 159", "league": "IPL", "sport": "Cricket"},
        {"home": "Lakers", "away": "Warriors", "score": "110 - 105", "league": "NBA", "sport": "Basketball"},
        {"home": "Celtics", "away": "Nets", "score": "99 - 101", "league": "NBA", "sport": "Basketball"},
        {"home": "Chelsea", "away": "Man City", "score": "1 - 2", "league": "Premier League", "sport": "Soccer"},
        {"home": "PSG", "away": "Lyon", "score": "3 - 1", "league": "Ligue 1", "sport": "Soccer"},
        {"home": "Dortmund", "away": "Bayern", "score": "2 - 3", "league": "Bundesliga", "sport": "Soccer"},
        {"home": "Sunrisers", "away": "Punjab", "score": "155 - 150", "league": "IPL", "sport": "Cricket"},
        {"home": "Clippers", "away": "Suns", "score": "120 - 118", "league": "NBA", "sport": "Basketball"},
        {"home": "Tottenham", "away": "Everton", "score": "2 - 0", "league": "Premier League", "sport": "Soccer"},
        {"home": "Napoli", "away": "Milan", "score": "1 - 1", "league": "Serie A", "sport": "Soccer"},
        {"home": "Atletico", "away": "Sevilla", "score": "2 - 1", "league": "La Liga", "sport": "Soccer"}
    ]

    if len(matches) < 15:
        matches.extend(demo_matches)

    return render_template("index.html", matches=matches[:15])

    # fallback if nothing live
    if not matches:
        matches.append({
            "home": "No live matches",
            "away": "",
            "score": "",
            "league": "",
            "sport": "",
            "status": ""
        })

    return render_template("index.html", matches=matches)


# ================= BASIC PAGES =================
@app.route("/fixtures")
def fixtures():
    return render_template("fixtures.html")


@app.route("/scores")
def scores():
    return render_template("scores.html")


@app.route("/teams")
def teams():
    return render_template("teams.html")


@app.route("/news")
def news():
    return render_template("news.html")


# ================= LEAGUE DEMO =================
@app.route("/league/<league_name>")
def league_page(league_name):

    leagues = {
        "premier-league": [
            {"match": "Arsenal vs Liverpool", "time": "LIVE 72'"},
            {"match": "Man City vs Chelsea", "time": "Tomorrow"},
        ],
        "laliga": [
            {"match": "Real Madrid vs Barcelona", "time": "LIVE 60'"},
            {"match": "Atletico vs Sevilla", "time": "20:00"},
        ],
        "seriea": [
            {"match": "Juventus vs Milan", "time": "LIVE 40'"},
            {"match": "Inter vs Napoli", "time": "Tomorrow"},
        ],
        "ipl": [
            {"match": "Mumbai Indians vs CSK", "time": "LIVE"},
            {"match": "RCB vs KKR", "time": "Tomorrow"},
        ],
        "nba": [
            {"match": "Lakers vs Warriors", "time": "LIVE"},
            {"match": "Celtics vs Nets", "time": "22:00"},
        ],
    }

    matches = leagues.get(league_name, [])

    return render_template("league.html", matches=matches, league=league_name)


# ================= LIVE DATA PAGE =================
@app.route("/live-data")
def live_data():

    url = "https://www.thesportsdb.com/api/v1/json/3/livescore.php?s=Soccer"
    matches = []

    try:
        response = requests.get(url, timeout=5)

        if response.status_code == 200 and response.text.strip():
            data = response.json()

            if data.get("events"):
                for event in data["events"]:
                    matches.append({
                        "home": event.get("strHomeTeam"),
                        "away": event.get("strAwayTeam"),
                        "score": f"{event.get('intHomeScore') or 0} - {event.get('intAwayScore') or 0}",
                        "league": event.get("strLeague")
                    })

    except Exception as e:
        print("API error:", e)

    return render_template("live.html", matches=matches)


# ================= STANDINGS =================
@app.route("/standings")
def standings():

    url = "https://www.thesportsdb.com/api/v1/json/3/lookuptable.php?l=4328&s=2023-2024"
    teams = []

    try:
        response = requests.get(url, timeout=5)

        if response.status_code == 200 and response.text.strip():
            data = response.json()

            if data.get("table"):
                for team in data["table"]:
                    teams.append({
                        "position": team.get("intRank"),
                        "name": team.get("strTeam"),
                        "played": team.get("intPlayed"),
                        "points": team.get("intPoints")
                    })

    except Exception as e:
        print("API error:", e)

    return render_template("standings.html", teams=teams)


# ================= MATCH DETAILS =================
@app.route("/match/<home>/<away>")
def match_details(home, away):

    home = home.replace("-", " ")
    away = away.replace("-", " ")

    match = {
        "home": home,
        "away": away,
        "score": "2 - 1",
        "possession": "55% - 45%",
        "shots": "10 - 7",
        "status": "LIVE"
    }

    return render_template("match.html", match=match)


# ================= RUN APP =================
if __name__ == "__main__":
    app.run(debug=True, port=5001)