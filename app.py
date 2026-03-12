from flask import Flask, render_template

app = Flask(__name__)

# Home page
@app.route("/")
def home():
    return render_template("index.html")

# Alphabets page
@app.route("/alphabets")
def alphabets():
    return render_template("alphabets.html")

# Numbers page
@app.route("/numbers")
def numbers():
    # Words for numbers 1 to 20
    num_words = {
        1: "One", 2: "Two", 3: "Three", 4: "Four", 5: "Five",
        6: "Six", 7: "Seven", 8: "Eight", 9: "Nine", 10: "Ten",
        11: "Eleven", 12: "Twelve", 13: "Thirteen", 14: "Fourteen",
        15: "Fifteen", 16: "Sixteen", 17: "Seventeen", 18: "Eighteen",
        19: "Nineteen", 20: "Twenty"
    }
    number_list = list(range(1, 101))  # Numbers 1 to 100
    return render_template("numbers.html", numbers=number_list, num_words=num_words)

@app.route("/colors")
def colors():
    colors_dict = {
        "Red": "red",
        "Green": "green",
        "Blue": "blue",
        "Yellow": "yellow",
        "Orange": "orange",
        "Purple": "purple",
        "Pink": "pink",
        "Brown": "brown",
        "Black": "black",
        "White": "white",
        "Cyan": "cyan",
        "Magenta": "magenta",
        "Lime": "lime",
        "Gray": "gray"
    }
    return render_template("colors.html", colors=colors_dict)

if __name__ == "__main__":
    app.run(debug=True)