from flask import Blueprint, render_template, request, redirect, url_for, flash
from flask_login import login_user, logout_user, login_required, current_user

from werkzeug.security import generate_password_hash, check_password_hash

from extensions import db
from models.user import User

auth_bp = Blueprint("auth", __name__)


# ---------------- REGISTER ---------------- #

@auth_bp.route("/register", methods=["GET", "POST"])
def register():

    if request.method == "POST":

        username = request.form.get("username")
        email = request.form.get("email")
        password = request.form.get("password")

        user = User.query.filter_by(email=email).first()

        if user:
            flash("Email already registered.", "danger")
            return redirect(url_for("auth.register"))

        new_user = User(
            username=username,
            email=email
        )

        new_user.set_password(password)

        db.session.add(new_user)
        db.session.commit()

        flash("Registration successful! Please login.", "success")

        return redirect(url_for("auth.login"))

    return render_template("register.html")


# ---------------- LOGIN ---------------- #

@auth_bp.route("/login", methods=["GET", "POST"])
def login():

    if request.method == "POST":

        email = request.form.get("email")
        password = request.form.get("password")

        user = User.query.filter_by(email=email).first()

        if user and user.check_password(password):

            login_user(user)

            flash("Login successful!", "success")

            return redirect(url_for("task.dashboard"))

        flash("Invalid email or password.", "danger")

    return render_template("login.html")


# ---------------- LOGOUT ---------------- #

@auth_bp.route("/logout")
@login_required
def logout():

    logout_user()

    flash("Logged out successfully.", "success")

    return redirect(url_for("auth.login"))


# ---------------- PROFILE ---------------- #

@auth_bp.route("/profile")
@login_required
def profile():

    return render_template(
        "profile.html",
        total_tasks=len(current_user.tasks),
        completed_tasks=len(
            [t for t in current_user.tasks if t.status == "Completed"]
        ),
        pending_tasks=len(
            [t for t in current_user.tasks if t.status != "Completed"]
        )
    )


# ---------------- UPDATE PROFILE ---------------- #

@auth_bp.route("/update_profile", methods=["POST"])
@login_required
def update_profile():

    username = request.form.get("username")
    email = request.form.get("email")
    password = request.form.get("password")

    current_user.username = username
    current_user.email = email

    if password and password.strip():
        current_user.set_password(password)

    db.session.commit()

    flash("Profile updated successfully!", "success")

    return redirect(url_for("auth.profile"))