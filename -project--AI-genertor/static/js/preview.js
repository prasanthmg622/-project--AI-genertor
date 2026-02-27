async function generateCode(projectId) {
    const btn = document.getElementById('genFullCodeBtn');
    const OriginalHtml = btn.innerHTML;

    btn.disabled = true;
    btn.innerHTML = '<i class="fas fa-spinner fa-spin me-2"></i>Generating logic...';

    try {
        const response = await fetch(`/generate_code/${projectId}`);
        const data = await response.json();

        if (data.files) {
            projectFiles = data.files;
            updateFileTree(data.files);
            document.getElementById('codeGenSection').classList.add('d-none');
            // View first file
            const firstFile = Object.keys(data.files)[0];
            viewFile(firstFile);
        } else {
            alert('Failed to generate code.');
        }
    } catch (error) {
        console.error('Error:', error);
        alert('An error occurred.');
    } finally {
        btn.disabled = false;
        btn.innerHTML = OriginalHtml;
    }
}

function updateFileTree(files) {
    const tree = document.getElementById('fileTree');
    tree.innerHTML = '';
    Object.keys(files).forEach((filename, index) => {
        const btn = document.createElement('button');
        btn.className = 'list-group-item list-group-item-action bg-transparent text-white border-0 py-2 small';
        btn.onclick = () => viewFile(filename);
        btn.innerHTML = `<i class="fas fa-file-code me-2 text-info"></i>${filename}`;
        tree.appendChild(btn);
    });
}

function viewFile(filename) {
    const code = projectFiles[filename];
    const codeBlock = document.getElementById('codeBlock');
    const currentFilename = document.getElementById('currentFilename');

    currentFilename.innerText = filename;
    codeBlock.textContent = code;

    // Set language based on extension
    let lang = 'python';
    if (filename.endsWith('.html')) lang = 'html';
    else if (filename.endsWith('.css')) lang = 'css';
    else if (filename.endsWith('.js')) lang = 'javascript';
    else if (filename.endsWith('.md')) lang = 'markdown';
    else if (filename.endsWith('.ino')) lang = 'cpp';

    codeBlock.className = `language-${lang}`;
    Prism.highlightElement(codeBlock);

    // Update active state in tree
    document.querySelectorAll('#fileTree button').forEach(btn => {
        if (btn.innerText.trim() === filename) {
            btn.classList.add('bg-secondary', 'bg-opacity-25');
        } else {
            btn.classList.remove('bg-secondary', 'bg-opacity-25');
        }
    });
}

function copyCode() {
    const code = document.getElementById('codeBlock').textContent;
    navigator.clipboard.writeText(code).then(() => {
        // Simple feedback
        const btn = event.currentTarget;
        const icon = btn.querySelector('i');
        icon.className = 'fas fa-check text-success';
        setTimeout(() => {
            icon.className = 'fas fa-copy';
        }, 2000);
    });
}
