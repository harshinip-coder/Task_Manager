from flask import Blueprint, request, jsonify
from flask_login import login_required, current_user
from datetime import datetime

from extensions import db
from models.task import Task

api_bp = Blueprint("api", __name__)


# ---------------- GET TASKS (JSON API) ---------------- #

@api_bp.route("/tasks", methods=["GET"])
@login_required
def get_tasks():

    tasks = Task.query.filter_by(user_id=current_user.id).all()

    data = []

    for t in tasks:
        data.append({
            "id": t.id,
            "title": t.title,
            "description": t.description,
            "priority": t.priority,
            "category": t.category,
            "status": t.status,
            "due_date": str(t.due_date) if t.due_date else None
        })

    return jsonify(data)


# ---------------- ADD TASK (API) ---------------- #

@api_bp.route("/tasks", methods=["POST"])
@login_required
def create_task():

    data = request.json

    due_date = None

    if data.get("due_date"):
        due_date = datetime.strptime(
            data["due_date"],
            "%Y-%m-%d"
        ).date()

    task = Task(
        title=data.get("title"),
        description=data.get("description"),
        priority=data.get("priority"),
        category=data.get("category"),
        status="Pending",
        due_date=due_date,
        user_id=current_user.id
    )

    db.session.add(task)
    db.session.commit()

    return jsonify({"message": "Task created successfully"}), 201


# ---------------- DELETE TASK (API) ---------------- #

@api_bp.route("/tasks/<int:id>", methods=["DELETE"])
@login_required
def delete_task(id):

    task = Task.query.filter_by(
        id=id,
        user_id=current_user.id
    ).first_or_404()

    db.session.delete(task)
    db.session.commit()

    return jsonify({"message": "Task deleted"})


# ---------------- COMPLETE TASK (API) ---------------- #

@api_bp.route("/tasks/<int:id>/complete", methods=["PUT"])
@login_required
def complete_task(id):

    task = Task.query.filter_by(
        id=id,
        user_id=current_user.id
    ).first_or_404()

    task.status = "Completed"

    db.session.commit()

    return jsonify({"message": "Task completed"})