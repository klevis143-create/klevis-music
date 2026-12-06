from flask import Flask, render_template

app = Flask(__name__)

@app.route("/")
def home():
    brani = [
        {
            "titolo": "Brano Demo 1 (es. Traccia Metal / Rock)",
            "ruolo": "Chitarra, Basso, Batteria, Voce Growl/Scream, Mix & Master",
            "genere": "Metal / Alternative",
            "file": "demo.mp3",
        },
        {
            "titolo": "Brano Demo 2 (es. Produzione Completa)",
            "ruolo": "Composizione, Arrangiamento, Mix & Master",
            "genere": "Rock / Hardcore",
            "file": "demo2.mp3",
        },
    ]
    return render_template("index.html", brani=brani)

if __name__ == "__main__":
    app.run(debug=True)