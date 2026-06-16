from flask import Flask, render_template, request, redirect
import sqlite3

app = Flask(__name__)


def init_db():
    conn = sqlite3.connect("sample.db")
    cur = conn.cursor()

    cur.execute("""
    CREATE TABLE IF NOT EXISTS people (
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        name TEXT,
        mbti TEXT,
        intro TEXT
    )
    """)

    conn.commit()
    conn.close()


@app.route("/", methods=["GET", "POST"])
def form():
    if request.method == "GET":
        return render_template("form.html")

    name = request.form["name"]
    mbti = request.form["mbti"]
    intro = request.form["intro"]

    if name == "" or mbti == "" or intro == "":
        return render_template("error.html")

    conn = sqlite3.connect("sample.db")
    cur = conn.cursor()

    cur.execute(
        "INSERT INTO people (name, mbti, intro) VALUES (?, ?, ?)",
        (name, mbti, intro)
    )

    conn.commit()

    cur.execute("SELECT id, name, mbti, intro FROM people")
    data = cur.fetchall()

    conn.close()

    return render_template("list.html", data=data)


@app.route("/list")
def list_page():
    conn = sqlite3.connect("sample.db")
    cur = conn.cursor()

    cur.execute("SELECT id, name, mbti, intro FROM people")
    data = cur.fetchall()

    conn.close()

    return render_template("list.html", data=data)


@app.route("/detail/<person_id>")
def detail(person_id):
    conn = sqlite3.connect("sample.db")
    cur = conn.cursor()

    cur.execute(
        "SELECT id, name, mbti, intro FROM people WHERE id = ?",
        (person_id,)
    )

    data = cur.fetchone()

    conn.close()

    return render_template("detail.html", data=data)


@app.route("/edit/<person_id>", methods=["GET", "POST"])
def edit(person_id):
    conn = sqlite3.connect("sample.db")
    cur = conn.cursor()

    if request.method == "GET":
        cur.execute(
            "SELECT id, name, mbti, intro FROM people WHERE id = ?",
            (person_id,)
        )

        data = cur.fetchone()

        conn.close()

        return render_template("edit.html", data=data)

    name = request.form["name"]
    mbti = request.form["mbti"]
    intro = request.form["intro"]

    if name == "" or mbti == "" or intro == "":
        conn.close()
        return render_template("error.html")

    cur.execute(
        "UPDATE people SET name = ?, mbti = ?, intro = ? WHERE id = ?",
        (name, mbti, intro, person_id)
    )

    conn.commit()
    conn.close()

    return redirect("/detail/" + person_id)

@app.route("/delete/<person_id>")
def delete(person_id):
    conn = sqlite3.connect("sample.db")
    cur = conn.cursor()

    cur.execute(
        "DELETE FROM people WHERE id = ?",
        (person_id,)
    )

    conn.commit()
    conn.close()

    return redirect("/list")
if __name__ == "__main__":
    init_db()
    app.run(debug=True)