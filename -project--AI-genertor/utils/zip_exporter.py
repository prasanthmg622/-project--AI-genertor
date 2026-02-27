import io
import zipfile
from flask import send_file

def create_project_zip(project_name, files_dict):
    memory_file = io.BytesIO()
    with zipfile.ZipFile(memory_file, 'w', zipfile.ZIP_DEFLATED) as zf:
        for file_path, content in files_dict.items():
            zf.writestr(file_path, content)
    
    memory_file.seek(0)
    return memory_file

def download_zip(project_name, files_dict):
    zip_buffer = create_project_zip(project_name, files_dict)
    filename = f"{project_name.lower().replace(' ', '_')}_project.zip"
    return send_file(
        zip_buffer,
        mimetype='application/zip',
        as_attachment=True,
        download_name=filename
    )
