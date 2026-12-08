from flask import Flask, render_template
from service import get_custom_news

app = Flask(__name__)


@app.route("/")
def home():
    get_tech_news = get_custom_news(
        endpoint="everything",
        params={
            "q": '("PS2" OR "gamecube" OR "gba" OR "retro games" OR "classic video games")',
            "language": "en",
            "sortBy": "publishedAt",
            "pageSize": 5,
        },
    )

    get_sports_news = get_custom_news(
        endpoint="everything",
        params={
            "q": '"English Premier League" OR "Champions League"',
            "sortBy": "publishedAt",
            "language": "en",
            "pageSize": 5,
        },
    )

    get_eu_news = get_custom_news(
        endpoint="everything",
        params={
            "q": '"greece history" OR "greek dancing" OR "Peloponnese"',
            "sortBy": "publishedAt",
            "language": "en",
            "pageSize": 5,
        },
    )

    get_dinosaur_news = get_custom_news(
        endpoint="everything",
        params={
            "q": '"dinosaur bones" OR "dinosaur fossils" OR "fossils" OR "prehistoric"',
            "domains": (
                "nature.com,"
                "sciencenews.org,"
                "smithsonianmag.com,"
                "livescience.com,"
                "theguardian.com,"
                "abc.net.au"
            ),
            "language": "en",
            "sortBy": "publishedAt",
            "pageSize": 5,
        },
    )

    results_tech = get_tech_news.get("articles", [])
    results_sports = get_sports_news.get("articles", [])
    results_eu = get_eu_news.get("articles", [])
    results_dinosaurs = get_dinosaur_news.get("articles", [])
    count_of_articles_fetched = (
        results_tech.__len__()
        + results_sports.__len__()
        + results_eu.__len__()
        + results_dinosaurs.__len__()
    )
    return render_template(
        "index.html",
        results_tech=results_tech,
        results_sports=results_sports,
        results_eu=results_eu,
        results_dinosaurs=results_dinosaurs,
        count_of_articles_fetched=count_of_articles_fetched,
    )


@app.route("/health")
def health():
    return {"status": "healthy"}, 200

if __name__ == "__main__":
    app.run(debug=False)

