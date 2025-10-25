import datetime
from flask import Blueprint, render_template, request, redirect, url_for
import os
import json

posts_bp = Blueprint('posts', __name__)

@posts_bp.route("/")
def home():
    todos_posts = os.listdir("posts_content")
    all_posts = []
    for post in todos_posts:
        with open(f"posts_content/{post}", "r", encoding='utf-8') as f:
            data = json.load(f)
            post_titulo = data["Título"]
            post_tags = data["Tags"]
            all_posts.append((post_titulo, post_tags))
    return render_template("index.html", posts=all_posts)

@posts_bp.route("/posts/<post_titulo>")
def show_post(post_titulo):
    with open(f"posts_content/{post_titulo}.json", "r", encoding='utf-8') as f:
        post_data = json.load(f)
    return render_template("post.html", post_content=post_data)

@posts_bp.route("/criar_post", methods=["GET", "POST"])
def criar_post():
    if request.method == "POST":
        titulo = request.form.get("titulo")
        tags = request.form.get("tags")
        texto = request.form.get("texto")

        # Salvar o post em um arquivo
        post_data = {
            "Título": titulo,
            "Data": datetime.date.today().strftime("%Y-%m-%d"),
            "Conteúdo": texto,
            "Tags": tags.replace(" ", "").split(",")
        }

        with open(f"posts_content/{titulo}.json", "w", encoding='utf-8') as f:
            json.dump(post_data, f, ensure_ascii=False, indent=4)

        return redirect(url_for("posts.show_post", post_titulo=titulo))

    return render_template("criar_post.html")