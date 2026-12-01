import html
import math

from flask import Flask, request

app = Flask(__name__)


def findSummation(n):
    try:
        number = int(n)
    except (TypeError, ValueError, OverflowError):
        return False

    if not isinstance(n, str) and number != n:
        return False
    if number <= 0:
        return False

    # Use the formula for the sum from 1 through number.
    return number * (number + 1) // 2


def uppercaseFirstAndLast(text):
    if not isinstance(text, str):
        return False

    # Split the text into words and uppercase each word's first and last letter.
    words = text.split()
    changed_words = []
    for word in words:
        if len(word) == 1:
            changed_words.append(word.upper())
        else:
            changed_words.append(word[0].upper() + word[1:-1] + word[-1].upper())
    return " ".join(changed_words)


def findAverageAndMedian(numbers):
    if not isinstance(numbers, str):
        return False

    # Treat commas and spaces as separators.
    parts = numbers.replace(",", " ").split()
    if not parts:
        return False

    try:
        values = [float(part) for part in parts]
    except ValueError:
        return False

    if not all(math.isfinite(value) for value in values):
        return False

    average = sum(values) / len(values)
    ordered = sorted(values)
    middle = len(ordered) // 2
    if len(ordered) % 2 == 1:
        median = ordered[middle]
    else:
        median = (ordered[middle - 1] + ordered[middle]) / 2

    return average, median


def findFourDigits(text):
    if not isinstance(text, str):
        return False

    # Return the first positive four-digit integer.
    for part in text.split():
        if part.isdigit():
            number = int(part)
            if 1000 <= number <= 9999:
                return number
    return False


@app.route("/")
def home():
    return """<!doctype html>
<html>
<body>
    <h1>Exercise 1</h1>
    <ul>
        <li><a href="/sum">Find a summation</a></li>
        <li><a href="/uppercase">Uppercase first and last letters</a></li>
        <li><a href="/stats">Find average and median</a></li>
        <li><a href="/fourdigits">Find a four-digit number</a></li>
    </ul>
</body>
</html>"""


@app.route("/sum", methods=["GET", "POST"])
def sum_page():
    n = request.form.get("n", "")
    result_html = ""
    if request.method == "POST":
        result = findSummation(n)
        result_html = f"<p>Result: {html.escape(str(result))}</p>"

    return f"""<!doctype html>
<html>
<body>
    <h1>Find a summation</h1>
    <form method="post">
        <label for="n">Positive integer:</label>
        <input id="n" name="n" value="{html.escape(n, quote=True)}">
        <button type="submit">Calculate</button>
    </form>
    {result_html}
    <p><a href="/">Home</a></p>
</body>
</html>"""


@app.route("/uppercase", methods=["GET", "POST"])
def uppercase_page():
    text = request.form.get("text", "")
    result_html = ""
    if request.method == "POST":
        result = uppercaseFirstAndLast(text)
        result_html = f"<p>Result: {html.escape(str(result))}</p>"

    return f"""<!doctype html>
<html>
<body>
    <h1>Uppercase first and last letters</h1>
    <form method="post">
        <label for="text">Text:</label>
        <input id="text" name="text" value="{html.escape(text, quote=True)}">
        <button type="submit">Change text</button>
    </form>
    {result_html}
    <p><a href="/">Home</a></p>
</body>
</html>"""


@app.route("/stats", methods=["GET", "POST"])
def stats_page():
    numbers = request.form.get("numbers", "")
    result_html = ""
    if request.method == "POST":
        result = findAverageAndMedian(numbers)
        if result is False:
            result_html = "<p>Result: False</p>"
        else:
            average = html.escape(str(result[0]))
            median = html.escape(str(result[1]))
            result_html = f"<p>Average: {average}; Median: {median}</p>"

    return f"""<!doctype html>
<html>
<body>
    <h1>Find average and median</h1>
    <form method="post">
        <label for="numbers">Numbers separated by spaces or commas:</label>
        <input id="numbers" name="numbers" value="{html.escape(numbers, quote=True)}">
        <button type="submit">Calculate</button>
    </form>
    {result_html}
    <p><a href="/">Home</a></p>
</body>
</html>"""


@app.route("/fourdigits", methods=["GET", "POST"])
def fourdigits_page():
    text = request.form.get("text", "")
    result_html = ""
    if request.method == "POST":
        result = findFourDigits(text)
        result_html = f"<p>Result: {html.escape(str(result))}</p>"

    return f"""<!doctype html>
<html>
<body>
    <h1>Find a four-digit number</h1>
    <form method="post">
        <label for="text">Numbers separated by spaces:</label>
        <input id="text" name="text" value="{html.escape(text, quote=True)}">
        <button type="submit">Find number</button>
    </form>
    {result_html}
    <p><a href="/">Home</a></p>
</body>
</html>"""


if __name__ == "__main__":
    app.run(debug=True)
