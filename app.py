import os
from flask import Flask, render_template, request, redirect, url_for, session, flash
from werkzeug.utils import secure_filename

from utils.pdf_reader import extract_text_from_pdf
from utils.text_chunker import chunk_text, save_chunks
from utils.search_engine import search_chunks
from utils.formatter import format_answer
app = Flask(__name__)
app.secret_key = os.environ.get("SECRET_KEY", "change_this_secret")

UPLOAD_FOLDER = "uploads"
EXTRACTED_FOLDER = "extracted_text"
CHUNKS_FOLDER = "chunks"

app.config["UPLOAD_FOLDER"] = UPLOAD_FOLDER

# Create folders if they don't exist
os.makedirs(UPLOAD_FOLDER, exist_ok=True)
os.makedirs(EXTRACTED_FOLDER, exist_ok=True)
os.makedirs(CHUNKS_FOLDER, exist_ok=True)


def dashboard(answer=""):
    if not session.get("username"):
        return redirect(url_for("login"))
    files = os.listdir(UPLOAD_FOLDER)

    return render_template(
        "index.html",
        files=files,
        username=session.get("username", ""),
        document_count=len(files),
        active_alarms=0,
        incidents=0,
        answer=answer
    )


@app.route("/")
def home():
    if not session.get("username"):
        return redirect(url_for("login"))
    return dashboard()


@app.route("/login", methods=["GET", "POST"])
def login():
    if request.method == "POST":
        username = request.form.get("username", "").strip()
        if not username:
            flash("Please enter a name to continue.")
            return render_template("login.html")
        session["username"] = username
        return redirect(url_for("home"))
    if session.get("username"):
        return redirect(url_for("home"))
    return render_template("login.html")


@app.route("/logout")
def logout():
    session.pop("username", None)
    return redirect(url_for("login"))


@app.route("/upload", methods=["POST"])
def upload_file():

    if "file" not in request.files:
        return redirect(url_for("home"))

    file = request.files["file"]

    if file.filename == "":
        return redirect(url_for("home"))

    if file and file.filename.endswith(".pdf"):

        filename = secure_filename(file.filename)

        pdf_path = os.path.join(
            UPLOAD_FOLDER,
            filename
        )

        file.save(pdf_path)

        print("PDF SAVED:", pdf_path)

        # Extract text
        text = extract_text_from_pdf(pdf_path)

        print("TEXT EXTRACTED")
        print("TEXT LENGTH:", len(text))

        # Save extracted text
        txt_name = filename.replace(".pdf", ".txt")

        txt_path = os.path.join(
            EXTRACTED_FOLDER,
            txt_name
        )

        with open(
            txt_path,
            "w",
            encoding="utf-8"
        ) as f:

            f.write(text)

        # Create chunks
        chunks = chunk_text(text)

        print("CHUNKS CREATED:", len(chunks))

        save_chunks(
            chunks,
            filename,
            CHUNKS_FOLDER
        )

    return redirect(url_for("home"))


@app.route("/search", methods=["POST"])
def search():

    query = request.form.get("query", "").strip()

    if query == "":
        return dashboard("Please enter a question.")

    answer = search_chunks(query)

    return dashboard(answer)


@app.route("/delete/<filename>", methods=["POST"])
def delete_file(filename):

    pdf_path = os.path.join(
        UPLOAD_FOLDER,
        filename
    )

    if os.path.exists(pdf_path):
        os.remove(pdf_path)

    txt_name = filename.replace(
        ".pdf",
        ".txt"
    )

    txt_path = os.path.join(
        EXTRACTED_FOLDER,
        txt_name
    )

    if os.path.exists(txt_path):
        os.remove(txt_path)

    chunk_name = filename.replace(
        ".pdf",
        "_chunks.json"
    )

    chunk_path = os.path.join(
        CHUNKS_FOLDER,
        chunk_name
    )

    if os.path.exists(chunk_path):
        os.remove(chunk_path)

    return redirect(url_for("home"))


if __name__ == "__main__":
    app.run(
        debug=True,
        use_reloader=False
    )