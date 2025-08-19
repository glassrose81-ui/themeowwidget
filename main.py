from flask import Flask, request, send_from_directory, render_template, url_for
import os

app = Flask(__name__)
UPLOAD_FOLDER = 'uploads'
os.makedirs(UPLOAD_FOLDER, exist_ok=True)

@app.route('/')
def index():
    return render_template('index.html')

@app.route('/upload', methods=['POST'])
def upload_file():
    if 'file' not in request.files:
        return 'No file part', 400
    file = request.files['file']
    if file.filename == '':
        return 'No selected file', 400
    filepath = os.path.join(UPLOAD_FOLDER, file.filename)
    file.save(filepath)
    download_url = url_for('uploaded_file', filename=file.filename, _external=True)
    return f'Upload thành công! Link để tải: <a href="{download_url}">{download_url}</a>'

@app.route('/uploads/<filename>')
def uploaded_file(filename):
    return send_from_directory(UPLOAD_FOLDER, filename, as_attachment=True)

@app.route('/files')
def list_files():
    files = os.listdir(UPLOAD_FOLDER)
    links = ''.join(f'<li><a href="/uploads/{f}">{f}</a></li>' for f in files)
    return f"<h2>Danh sách file đã upload:</h2><ul>{links}</ul>"
@app.route('/')
def home():
    return render_template('index.html')
if __name__ == '__main__':
    app.run(host='0.0.0.0', port=10000)
