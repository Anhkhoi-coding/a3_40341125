import html
import math
import os
import re
import secrets
from datetime import datetime, timezone

from flask import Flask, make_response, request, session, url_for

app = Flask(__name__)
# Use a private environment key when available, or create one for local development.
app.secret_key = os.environ.get("FLASK_SECRET_KEY") or secrets.token_hex(32)


def header():
    username = session.get("username")
    login_status = ""
    if isinstance(username, str) and username:
        login_status = (
            f'<p class="login-status">Logged in as {html.escape(username)}</p>'
        )

    return f"""<header class="site-header">
    <a class="brand" href="/">
        <img src="{url_for('static', filename='images/logo.svg')}" alt="Site logo">
        <span>SOEN 287 Assignment</span>
    </a>
    <nav aria-label="Main navigation">
        <a href="/">Home</a>
        <a href="/register">Create Account</a>
        <a href="/login">Login</a>
        <a href="/submit">Submit Form</a>
        <a href="/submissions">View Submissions</a>
        <a href="/logout">Log Out</a>
    </nav>
    {login_status}
    <p>Date and time: <span id="live-clock">Loading...</span></p>
    <script src="{url_for('static', filename='js/clock.js')}" defer></script>
</header>"""


def footer():
    return """<footer class="site-footer">
    <p>&copy; SOEN 287 Assignment</p>
    <a href="/privacy">Privacy/Disclaimer</a>
</footer>"""


def render_page(content):
    return f"""<!doctype html>
<html lang="en">
<head>
    <meta charset="utf-8">
    <meta name="viewport" content="width=device-width, initial-scale=1">
    <title>SOEN 287 Assignment</title>
    <link rel="stylesheet" href="{url_for('static', filename='css/site.css')}">
</head>
<body>
    {header()}
    <main>{content}</main>
    {footer()}
</body>
</html>"""


def findSummation(n):
    try:
        number = int(n)
    except (TypeError, ValueError, OverflowError):
        return False

    if not isinstance(n, str) and number != n:
        return False
    if number <= 0:
        return False

    return number * (number + 1) // 2


def uppercaseFirstAndLast(text):
    if not isinstance(text, str):
        return False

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
    return render_page("""<section class="page-heading">
        <p class="eyebrow">SOEN 287 · Assignment 3</p>
        <h1>Small exercises, clearly explained</h1>
        <p>Choose an exercise to explore its goal, try the example, and test your own input.</p>
    </section>
    <ul class="exercise-links">
        <li><a href="/sum"><span class="card-number">01</span><span><strong>Find a summation</strong><small>Add every whole number from 1 up to your chosen number.</small></span><span class="card-arrow" aria-hidden="true">→</span></a></li>
        <li><a href="/uppercase"><span class="card-number">02</span><span><strong>Uppercase first and last letters</strong><small>Capitalize the beginning and end of each word.</small></span><span class="card-arrow" aria-hidden="true">→</span></a></li>
        <li><a href="/stats"><span class="card-number">03</span><span><strong>Find average and median</strong><small>Summarize a list of numbers in two useful ways.</small></span><span class="card-arrow" aria-hidden="true">→</span></a></li>
        <li><a href="/fourdigits"><span class="card-number">04</span><span><strong>Find a four-digit number</strong><small>Return the first four-digit integer in your input.</small></span><span class="card-arrow" aria-hidden="true">→</span></a></li>
        <li><a href="/visits"><span class="card-number">05</span><span><strong>Count visits</strong><small>See your visit count and previous visit time.</small></span><span class="card-arrow" aria-hidden="true">→</span></a></li>
        <li><a href="/phone"><span class="card-number">06</span><span><strong>Validate a phone number</strong><small>Check a number against the required format.</small></span><span class="card-arrow" aria-hidden="true">→</span></a></li>
    </ul>""")


@app.route("/sum", methods=["GET", "POST"])
def sum_page():
    n = request.form.get("n", "")
    result_html = ""
    if request.method == "POST":
        result = findSummation(n)
        result_html = f"<p>Result: {html.escape(str(result))}</p>"

    return render_page(f"""
    <section class="page-heading">
        <p class="eyebrow">Exercise 1 · 01</p>
        <h1>Find a summation</h1>
        <p>Add all the whole numbers from 1 through a positive integer <strong>n</strong>.</p>
    </section>
    <section class="example-box" aria-label="Summation example">
        <h2>Example</h2>
        <p>For <code>n = 5</code>, calculate <code>1 + 2 + 3 + 4 + 5</code>. The result is <strong>15</strong>.</p>
        <p class="tip">Enter a positive integer such as 5. Zero, negative numbers, and non-integers are not accepted.</p>
    </section>
    <form method="post" class="exercise-form">
        <label for="n">Positive integer:</label>
        <input id="n" name="n" inputmode="numeric" placeholder="For example, 5" value="{html.escape(n, quote=True)}">
        <button type="submit">Calculate</button>
    </form>
    {f'<p class="result" role="status">{html.escape(str(result))}</p>' if request.method == "POST" else result_html}
    <p class="back-link"><a href="/">← All exercises</a></p>
""")


@app.route("/uppercase", methods=["GET", "POST"])
def uppercase_page():
    text = request.form.get("text", "")
    result_html = ""
    if request.method == "POST":
        result = uppercaseFirstAndLast(text)
        result_html = f"<p>Result: {html.escape(str(result))}</p>"

    return render_page(f"""
    <section class="page-heading">
        <p class="eyebrow">Exercise 1 · 02</p>
        <h1>Uppercase first and last letters</h1>
        <p>For each word, capitalize its first and last letter while leaving the letters in between unchanged.</p>
    </section>
    <section class="example-box" aria-label="Uppercase example">
        <h2>Example</h2>
        <p><code>hello world</code> becomes <strong>HellO WorlD</strong>.</p>
        <p class="tip">Words are separated by whitespace. A one-letter word is simply converted to uppercase.</p>
    </section>
    <form method="post" class="exercise-form">
        <label for="text">Text:</label>
        <input id="text" name="text" placeholder="For example, hello world" value="{html.escape(text, quote=True)}">
        <button type="submit">Change text</button>
    </form>
    {f'<p class="result" role="status">{html.escape(str(result))}</p>' if request.method == "POST" else result_html}
    <p class="back-link"><a href="/">← All exercises</a></p>
""")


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

    return render_page(f"""
    <section class="page-heading">
        <p class="eyebrow">Exercise 1 · 03</p>
        <h1>Find average and median</h1>
        <p>Enter a list of numbers to calculate its mean (average) and median (middle value).</p>
    </section>
    <section class="example-box" aria-label="Average and median example">
        <h2>Example</h2>
        <p>For <code>2, 4, 6, 8</code>, the average is <strong>5</strong> and the median is <strong>5</strong> (the mean of 4 and 6).</p>
        <p class="tip">Separate values with spaces or commas. With an even number of values, the median is the average of the two middle values after sorting.</p>
    </section>
    <form method="post" class="exercise-form">
        <label for="numbers">Numbers (separate with spaces or commas):</label>
        <input id="numbers" name="numbers" inputmode="decimal" placeholder="For example, 2, 4, 6, 8" value="{html.escape(numbers, quote=True)}">
        <button type="submit">Calculate</button>
    </form>
    {f'<p class="result" role="status">Average: {average}; Median: {median}</p>' if request.method == "POST" and result is not False else result_html}
    <p class="back-link"><a href="/">← All exercises</a></p>
""")


@app.route("/fourdigits", methods=["GET", "POST"])
def fourdigits_page():
    text = request.form.get("text", "")
    result_html = ""
    if request.method == "POST":
        result = findFourDigits(text)
        result_html = f"<p>Result: {html.escape(str(result))}</p>"

    return render_page(f"""
    <section class="page-heading">
        <p class="eyebrow">Exercise 1 · 04</p>
        <h1>Find a four-digit number</h1>
        <p>Scan the input from left to right and return the first positive integer with exactly four digits.</p>
    </section>
    <section class="example-box" aria-label="Four-digit number example">
        <h2>Example</h2>
        <p>In <code>25 2026 9 4800</code>, the first four-digit number is <strong>2026</strong>.</p>
        <p class="tip">Separate values with spaces. Numbers with fewer or more than four digits are skipped; if none are found, the result is False.</p>
    </section>
    <form method="post" class="exercise-form">
        <label for="text">Numbers separated by spaces:</label>
        <input id="text" name="text" inputmode="numeric" placeholder="For example, 25 2026 9" value="{html.escape(text, quote=True)}">
        <button type="submit">Find number</button>
    </form>
    {f'<p class="result" role="status">{html.escape(str(result))}</p>' if request.method == "POST" else result_html}
    <p class="back-link"><a href="/">← All exercises</a></p>
""")


@app.route("/visits")
def visits_page():
    count_cookie = request.cookies.get("visit_count")
    timestamp_cookie = request.cookies.get("previous_visit")
    now = datetime.now().astimezone()

    if count_cookie is None and timestamp_cookie is None:
        visit_count = 1
        message = "Welcome to my webpage! It is your first time that you are here."
    else:
        if count_cookie is None or timestamp_cookie is None:
            return make_response(
                render_page("<p>Invalid visit cookies.</p>"),
                400,
            )

        try:
            visit_count = int(count_cookie) + 1
            previous_timestamp = int(timestamp_cookie)
            previous_visit = datetime.fromtimestamp(
                previous_timestamp, timezone.utc
            ).astimezone()
        except (ValueError, OverflowError, OSError):
            return make_response(
                render_page("<p>Invalid visit cookies.</p>"),
                400,
            )

        if visit_count <= 1:
            return make_response(
                render_page("<p>Invalid visit cookies.</p>"),
                400,
            )

        zone_name = previous_visit.strftime("%Z")
        if " " in zone_name:
            zone_name = "".join(word[0] for word in zone_name.split())
        last_visit = (
            f"{previous_visit.strftime('%a %b')} {previous_visit.day} "
            f"{previous_visit.strftime('%H:%M:%S')} {zone_name} "
            f"{previous_visit.year}"
        )
        message = (
            f"Hello, this is the {visit_count} time that you are visiting "
            f"my webpage. Last time you visited my webpage on: {last_visit}"
        )

    response = make_response(
        render_page(f"<p>{html.escape(message)}</p>")
    )
    response.set_cookie("visit_count", str(visit_count))
    response.set_cookie("previous_visit", str(int(now.timestamp())))
    return response


@app.route("/phone", methods=["GET", "POST"])
def phone_page():
    name = request.form.get("name", "")
    phone_number = request.form.get("phone_number", "")
    result_html = ""

    if request.method == "POST":
        escaped_name = html.escape(name)
        if re.fullmatch(r"[0-9]{3}-[0-9]{3}-[0-9]{4}", phone_number):
            result_html = f"<p>{escaped_name}: the number is valid.</p>"
        else:
            result_html = f"<p>{escaped_name}: the number is invalid.</p>"

    return render_page(f"""
    <h1>Validate a telephone number</h1>
    <form method="post">
        <label for="name">Name:</label>
        <input id="name" name="name" value="{html.escape(name, quote=True)}">
        <label for="phone_number">Telephone number (ddd-ddd-dddd):</label>
        <input id="phone_number" name="phone_number" value="{html.escape(phone_number, quote=True)}">
        <button type="submit">Check number</button>
    </form>
    {result_html}
    <p><a href="/">Home</a></p>
""")


@app.route("/register", methods=["GET", "POST"])
def register_page():
    username = request.form.get("username", "")
    password = request.form.get("password", "")
    message = ""

    if request.method == "POST":
        username_is_valid = re.fullmatch(r"[A-Za-z0-9]+", username) is not None
        password_is_valid = (
            re.fullmatch(r"(?=.*[A-Za-z])(?=.*[0-9])[A-Za-z0-9]{4,}", password)
            is not None
        )

        if not username_is_valid:
            message = "Use only letters and digits for the username."
        elif not password_is_valid:
            message = (
                "The password must be at least 4 characters and include "
                "a letter and a digit."
            )
        else:
            username_is_taken = False
            with open("users.txt", "r", encoding="utf-8") as user_file:
                for line in user_file:
                    existing_username, separator, _ = line.rstrip("\r\n").partition(":")
                    if separator and existing_username == username:
                        username_is_taken = True
                        break

            if username_is_taken:
                message = "That username is taken. Please choose another."
            else:
                with open("users.txt", "a", encoding="utf-8") as user_file:
                    user_file.write(f"{username}:{password}\n")
                message = f"Account created for {username}."
                username = ""

    message_html = f'<p role="status">{html.escape(message)}</p>' if message else ""
    return render_page(f"""
    <h1>Create an account</h1>
    <form id="register-form" method="post">
        <label for="username">Username:</label>
        <input id="username" name="username" value="{html.escape(username, quote=True)}"
               autocomplete="username">
        <label for="password">Password:</label>
        <input id="password" name="password" type="password"
               autocomplete="new-password">
        <button type="submit">Create account</button>
    </form>
    <p id="register-message" role="alert"></p>
    {message_html}
    <script src="{url_for('static', filename='js/register.js')}" defer></script>
""")


@app.route("/login", methods=["GET", "POST"])
def login_page():
    username = request.form.get("username", "")
    password = request.form.get("password", "")
    message = ""

    if request.method == "POST":
        username_is_valid = re.fullmatch(r"[A-Za-z0-9]+", username) is not None
        password_is_valid = (
            re.fullmatch(r"(?=.*[A-Za-z])(?=.*[0-9])[A-Za-z0-9]{4,}", password)
            is not None
        )

        if not username_is_valid:
            message = "Use only letters and digits for the username."
        elif not password_is_valid:
            message = (
                "The password must be at least 4 characters and include "
                "a letter and a digit."
            )
        else:
            credentials_match = False
            with open("users.txt", "r", encoding="utf-8") as user_file:
                for line in user_file:
                    saved_username, separator, saved_password = (
                        line.rstrip("\r\n").partition(":")
                    )
                    if (
                        separator
                        and saved_username == username
                        and saved_password == password
                    ):
                        credentials_match = True
                        break

            if credentials_match:
                session["username"] = username
                message = f"Login successful for {username}."
            else:
                message = "Username or password is incorrect."

    message_html = f'<p role="status">{html.escape(message)}</p>' if message else ""
    return render_page(f"""
    <h1>Log in</h1>
    <form id="login-form" method="post">
        <label for="username">Username:</label>
        <input id="username" name="username" value="{html.escape(username, quote=True)}"
               autocomplete="username">
        <label for="password">Password:</label>
        <input id="password" name="password" type="password"
               autocomplete="current-password">
        <button type="submit">Log in</button>
    </form>
    <p id="login-message" role="alert"></p>
    {message_html}
    <script src="{url_for('static', filename='js/login.js')}" defer></script>
""")


@app.route("/logout")
def logout_page():
    session.clear()
    return render_page("<h1>Logged out</h1><p>You have been logged out.</p>")


@app.route("/submit", methods=["GET", "POST"])
def submit_page():
    username = session.get("username")
    if (
        not isinstance(username, str)
        or re.fullmatch(r"[A-Za-z0-9]+", username) is None
    ):
        return render_page(
            '<p>Please <a href="/login">log in</a> first to submit the form.</p>'
        )

    rating = request.form.get("rating", "1")
    comments = request.form.get("comments", "")
    message = ""

    if request.method == "POST":
        if ":" in rating or ":" in comments:
            message = "Colons are not allowed in the form fields. Please remove them."
        else:
            rating = rating.strip()
            comments = " ".join(comments.split())
            if rating not in {"1", "2", "3", "4", "5"}:
                message = "Choose a rating from 1 to 5."
            else:
                with open("submissions.txt", "r", encoding="utf-8") as submissions_file:
                    lines = submissions_file.readlines()

                if lines:
                    last_line = lines[-1].rstrip("\r\n")
                    last_id = int(last_line.partition(":")[0])
                    submission_id = last_id + 1
                else:
                    submission_id = 1

                with open("submissions.txt", "a", encoding="utf-8") as submissions_file:
                    submissions_file.write(
                        f"{submission_id}:{username}:{rating}:{comments}\n"
                    )

                message = f"Submission saved with ID {submission_id}."
                rating = "1"
                comments = ""

    message_html = f'<p role="status">{html.escape(message)}</p>' if message else ""
    return render_page(f"""
    <h1>Survey / Registration Form</h1>
    <form method="post">
        <label for="rating">Rating:</label>
        <select id="rating" name="rating">
            <option value="1">1</option>
            <option value="2">2</option>
            <option value="3">3</option>
            <option value="4">4</option>
            <option value="5">5</option>
        </select>
        <label for="comments">Comments:</label>
        <textarea id="comments" name="comments">{html.escape(comments)}</textarea>
        <button type="submit">Submit</button>
    </form>
    {message_html}
""")


@app.route("/submissions")
def submissions_page():
    try:
        with open("submissions.txt", "r", encoding="utf-8") as submissions_file:
            lines = submissions_file.readlines()
    except FileNotFoundError:
        lines = []

    submissions = []
    malformed_count = 0
    for line in lines:
        line = line.rstrip("\r\n")
        if not line:
            continue

        fields = line.split(":", 3)
        if len(fields) == 4:
            submissions.append(fields)
        else:
            malformed_count += 1

    rows = []
    for fields in submissions:
        cells = "".join(
            f"<td>{html.escape(value)}</td>" for value in fields
        )
        rows.append(f"<tr>{cells}</tr>")

    if not rows:
        rows_html = '<tr><td colspan="4">No submissions yet.</td></tr>'
    else:
        rows_html = "\n".join(rows)

    warning_html = ""
    if malformed_count:
        warning_html = (
            "<p>Some stored submission rows were malformed and could not be shown.</p>"
        )

    return render_page(f"""
    <h1>View Submissions</h1>
    {warning_html}
    <table>
        <thead>
            <tr>
                <th scope="col">id</th>
                <th scope="col">username</th>
                <th scope="col">rating</th>
                <th scope="col">comments</th>
            </tr>
        </thead>
        <tbody>
            {rows_html}
        </tbody>
    </table>
""")


@app.route("/privacy")
def privacy_page():
    return render_page("""<h1>Privacy/Disclaimer</h1>
    <p>This assignment site uses cookies to count visits. Do not enter sensitive information.</p>""")


if __name__ == "__main__":
    app.run(debug=True)
