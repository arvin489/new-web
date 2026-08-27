from flask import Flask
import random

app = Flask(__name__)

@app.route("/")
def hello_world():
    return '<h1>Here we go!!</h1><a href="/random_facts">Click here for a random fact</a>'

@app.route("/random_facts")
def random_facts():
    facts = [
        "Studi tentang ketergantungan teknologi adalah salah satu bidang penelitian ilmiah modern yang paling relevan."
    ]
    
    return f'<h1>Random Fact: {random.choice(facts)}</h1>'
if __name__ == "__main__":
    app.run(debug=True)
