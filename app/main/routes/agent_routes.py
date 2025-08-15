from flask import Blueprint, current_app, request, jsonify
from app.agents.workflow import run_workflow

agent_bp = Blueprint("agent", __name__)

# ---------------- NEW ENDPOINT ----------------
@agent_bp.route("/run-agentic", methods=["POST"])
def run_agentic():
    """
        Takes user_query from request body,
        runs the multi-agent workflow, returns results.
    """
    try:
        data = request.get_json()
        if not data or "user_query" not in data:
            return jsonify({"status": "error", "error": "Missing 'user_query' in request"}), 400

        user_query = data["user_query"]
        result_state = run_workflow(user_query)

        return jsonify({
            "status": "success",
            "final_state": result_state
        })
    except Exception as e:
        return jsonify({"status": "error", "error": str(e)}), 500
