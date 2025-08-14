from flask import Flask, render_template, request, jsonify
from project import (
    list_sites, store_password, retrieve_password,
    delete_password, update_password, generate_password, mask_password
)

app = Flask(__name__)

@app.get("/")
def index():
    return render_template("index.html")


@app.get("/api/passwords")
def api_list():
    q = request.args.get("search")
    return jsonify({"sites": list_sites(q)})

@app.post("/api/passwords")
def api_create():
    data = request.get_json(force=True)
    site = data.get("site", "").strip()
    password = data.get("password", "")
    if not site or not password:
        return jsonify({"error": "site and password are required"}), 400
    store_password(site, password)
    return jsonify({"ok": True, "site": site})

@app.get("/api/passwords/<site>")
def api_read(site):
    pwd = retrieve_password(site)
    if pwd is None:
        return jsonify({"error": "not found"}), 404
    return jsonify({"site": site, "password": pwd, "masked": mask_password(pwd)})

@app.put("/api/passwords/<site>")
def api_update(site):
    data = request.get_json(force=True)
    new_password = data.get("password", "")
    if not new_password:
        return jsonify({"error": "password is required"}), 400
    try:
        update_password(site, new_password)
        return jsonify({"ok": True, "site": site})
    except KeyError:
        return jsonify({"error": "not found"}), 404

@app.delete("/api/passwords/<site>")
def api_delete(site):
    if delete_password(site):
        return jsonify({"ok": True})
    return jsonify({"error": "not found"}), 404

@app.get("/api/generate")
def api_generate():
    try:
        length = int(request.args.get("length", 16))
    except ValueError:
        length = 16
    return jsonify({"password": generate_password(length)})

if __name__ == "__main__":
    app.run(debug=True)
