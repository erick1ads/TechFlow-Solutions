from flask import Flask, render_template, request, redirect, url_for, flash
from models import init_db, get_db

def create_app(test_config=None):
    app = Flask(__name__)
    app.config.update(SECRET_KEY="troque-esta-chave-em-producao", DATABASE="techflow.db")
    if test_config:
        app.config.update(test_config)

    init_db(app.config["DATABASE"])

    @app.route("/")
    def index():
        status = request.args.get("status", "")
        priority = request.args.get("priority", "")
        db = get_db(app.config["DATABASE"])
        query = "SELECT * FROM tasks WHERE 1=1"
        params = []
        if status in ("A Fazer", "Em Progresso", "Concluída"):
            query += " AND status = ?"
            params.append(status)
        if priority in ("Baixa", "Média", "Alta"):
            query += " AND priority = ?"
            params.append(priority)
        query += " ORDER BY CASE priority WHEN 'Alta' THEN 1 WHEN 'Média' THEN 2 ELSE 3 END, id DESC"
        tasks = db.execute(query, params).fetchall()
        return render_template("index.html", tasks=tasks, selected_status=status, selected_priority=priority)

    @app.route("/tasks/new", methods=["GET", "POST"])
    def create_task():
        if request.method == "POST":
            title = request.form.get("title", "").strip()
            description = request.form.get("description", "").strip()
            priority = request.form.get("priority", "Média")
            if not title:
                flash("Informe um título para a tarefa.", "error")
                return render_template("task_form.html", task=None)
            if priority not in ("Baixa", "Média", "Alta"):
                priority = "Média"
            db = get_db(app.config["DATABASE"])
            db.execute("INSERT INTO tasks (title, description, priority, status) VALUES (?, ?, ?, ?)",
                       (title, description, priority, "A Fazer"))
            db.commit()
            flash("Tarefa cadastrada com sucesso.", "success")
            return redirect(url_for("index"))
        return render_template("task_form.html", task=None)

    @app.route("/tasks/<int:task_id>/edit", methods=["GET", "POST"])
    def edit_task(task_id):
        db = get_db(app.config["DATABASE"])
        task = db.execute("SELECT * FROM tasks WHERE id = ?", (task_id,)).fetchone()
        if task is None:
            flash("Tarefa não encontrada.", "error")
            return redirect(url_for("index"))
        if request.method == "POST":
            title = request.form.get("title", "").strip()
            description = request.form.get("description", "").strip()
            priority = request.form.get("priority", "Média")
            status = request.form.get("status", "A Fazer")
            if not title:
                flash("Informe um título para a tarefa.", "error")
                return render_template("task_form.html", task=task)
            if priority not in ("Baixa", "Média", "Alta"):
                priority = "Média"
            if status not in ("A Fazer", "Em Progresso", "Concluída"):
                status = "A Fazer"
            db.execute("""UPDATE tasks SET title=?, description=?, priority=?, status=? WHERE id=?""",
                       (title, description, priority, status, task_id))
            db.commit()
            flash("Tarefa atualizada com sucesso.", "success")
            return redirect(url_for("index"))
        return render_template("task_form.html", task=task)

    @app.post("/tasks/<int:task_id>/delete")
    def delete_task(task_id):
        db = get_db(app.config["DATABASE"])
        db.execute("DELETE FROM tasks WHERE id = ?", (task_id,))
        db.commit()
        flash("Tarefa excluída.", "success")
        return redirect(url_for("index"))

    return app

if __name__ == "__main__":
    create_app().run(debug=True)
