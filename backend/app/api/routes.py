from flask import Blueprint, jsonify

api_bp = Blueprint("api", __name__)

@api_bp.get("/openapi.json")
def openapi_stub():
    return jsonify({
        "openapi": "3.0.0",
        "info": {"title": "OpsGym API", "version": "0.1.0"},
        "paths": {
            "/health": {"get": {"summary": "Healthcheck"}},
            "/auth/login": {"post": {"summary": "Login (stub)"}},
            "/api/scenarios": {"get": {"summary": "List scenarios (stub)"}},
            "/api/runs": {"post": {"summary": "Start run (MVP)"}},
            "/api/runs/{id}": {"get": {"summary": "Get run (MVP)"}},
            "/api/runs/{id}/actions": {"post": {"summary": "Apply action (MVP)"}},
            "/api/runs/{id}/score": {"get": {"summary": "Get score (MVP)"}},
            "/api/runs/{id}/ai-suggest": {"post": {"summary": "AI suggest (MVP)"}}
        }
    }), 200

@api_bp.get("/scenarios")
def list_scenarios():
    return jsonify([
        {
            "id": "00000000-0000-0000-0000-000000000001",
            "title": "DB Pool Exhaustion",
            "description": "High p95 latency from connection pool saturation"
        }
    ])
