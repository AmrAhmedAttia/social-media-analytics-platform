from flask import Flask, render_template, request, redirect, url_for, session, jsonify

from services.post_service import PostService

from utils.decorators import login_required, log_action

from patterns.singleton import AppConfig
from patterns.command import CreatePostCommand, DeletePostCommand

from utils.pure_functions import (
    calculate_engagement,
    calculate_total_engagement,
    calculate_average_engagement,
    find_best_post,
    find_best_platform
)


config = AppConfig()

app = Flask(__name__)

app.secret_key = config.secret_key

users = []

post_service = PostService()


@app.route("/")
def home():
    return redirect(url_for("login"))


@app.route("/signup", methods=["GET", "POST"])
@log_action
def signup():
    if request.method == "POST":
        username = request.form["username"]
        email = request.form["email"]
        password = request.form["password"]

        user = {
            "username": username,
            "email": email,
            "password": password
        }

        users.append(user)

        return redirect(url_for("login"))

    return render_template("signup.html")


@app.route("/login", methods=["GET", "POST"])
@log_action
def login():
    if request.method == "POST":
        email = request.form["email"]
        password = request.form["password"]

        for user in users:
            if user["email"] == email and user["password"] == password:
                session["user"] = user["username"]
                return redirect(url_for("dashboard"))

        return "Invalid email or password"

    return render_template("login.html")


@app.route("/dashboard")
@login_required
@log_action
def dashboard():
    user_posts = post_service.get_user_posts(session["user"])

    total_posts = len(user_posts)
    total_likes = sum(post["likes"] for post in user_posts)
    total_comments = sum(post["comments"] for post in user_posts)
    total_shares = sum(post["shares"] for post in user_posts)

    return render_template(
        "dashboard.html",
        username=session["user"],
        total_posts=total_posts,
        total_likes=total_likes,
        total_comments=total_comments,
        total_shares=total_shares
    )


@app.route("/add-post", methods=["GET", "POST"])
@login_required
@log_action
def add_post():
    if request.method == "POST":
        platform = request.form["platform"]
        content = request.form["content"]
        likes = request.form["likes"]
        comments = request.form["comments"]
        shares = request.form["shares"]

        command = CreatePostCommand(
            post_service,
            session["user"],
            platform,
            content,
            likes,
            comments,
            shares
        )

        command.execute()

        return redirect(url_for("posts_list"))

    return render_template("add_post.html")


@app.route("/posts")
@login_required
@log_action
def posts_list():
    user_posts = post_service.get_user_posts(session["user"])

    return render_template("posts.html", posts=user_posts)


@app.route("/delete-post/<int:post_id>")
@login_required
@log_action
def delete_post(post_id):
    command = DeletePostCommand(
        post_service,
        post_id,
        session["user"]
    )

    command.execute()

    return redirect(url_for("posts_list"))


@app.route("/analytics")
@login_required
@log_action
def analytics():
    user_posts = post_service.get_user_posts(session["user"])

    total_engagement = calculate_total_engagement(user_posts)
    average_engagement = calculate_average_engagement(user_posts)
    best_post = find_best_post(user_posts)
    best_platform = find_best_platform(user_posts)

    best_engagement = 0

    if best_post:
        best_engagement = calculate_engagement(best_post)

    return render_template(
        "analytics.html",
        total_engagement=total_engagement,
        average_engagement=round(average_engagement, 2),
        best_post=best_post,
        best_engagement=best_engagement,
        best_platform=best_platform
    )


@app.route("/logout")
@login_required
@log_action
def logout():
    session.pop("user", None)
    return redirect(url_for("login"))


@app.route("/api/posts", methods=["GET"])
@login_required
@log_action
def api_get_posts():
    user_posts = post_service.get_user_posts(session["user"])

    return jsonify({
        "status": "success",
        "posts": user_posts
    })


@app.route("/api/posts", methods=["POST"])
@login_required
@log_action
def api_create_post():
    data = request.get_json()

    platform = data.get("platform")
    content = data.get("content")
    likes = data.get("likes")
    comments = data.get("comments")
    shares = data.get("shares")

    command = CreatePostCommand(
        post_service,
        session["user"],
        platform,
        content,
        likes,
        comments,
        shares
    )

    post = command.execute()

    return jsonify({
        "status": "success",
        "message": "Post created successfully",
        "post": post
    })


@app.route("/api/posts/<int:post_id>", methods=["DELETE"])
@login_required
@log_action
def api_delete_post(post_id):
    command = DeletePostCommand(
        post_service,
        post_id,
        session["user"]
    )

    result = command.execute()

    if result:
        return jsonify({
            "status": "success",
            "message": "Post deleted successfully"
        })

    return jsonify({
        "status": "error",
        "message": "Post not found"
    })


@app.route("/api/analytics", methods=["GET"])
@login_required
@log_action
def api_analytics():
    user_posts = post_service.get_user_posts(session["user"])

    total_engagement = calculate_total_engagement(user_posts)
    average_engagement = calculate_average_engagement(user_posts)
    best_post = find_best_post(user_posts)
    best_platform = find_best_platform(user_posts)

    best_engagement = 0

    if best_post:
        best_engagement = calculate_engagement(best_post)

    return jsonify({
        "status": "success",
        "analytics": {
            "total_engagement": total_engagement,
            "average_engagement": round(average_engagement, 2),
            "best_engagement": best_engagement,
            "best_platform": best_platform,
            "best_post": best_post
        }
    })


if __name__ == "__main__":
    app.run(debug=config.debug_mode)