from flask import Flask, jsonify, render_template
app = Flask(__name__)
@app.route('/') def index(): return render_template('index.html', name="snippet-share", desc="Share code snippets with syntax highlighting")
@app.route('/api/health') def health(): return jsonify({"app":"snippet-share","status":"ok"})
if __name__ == '__main__': app.run(port=5000)
