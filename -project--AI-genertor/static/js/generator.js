document.getElementById('generatorForm').addEventListener('submit', async (e) => {
    e.preventDefault();

    const formData = {
        domain: document.getElementById('domain').value,
        budget: document.getElementById('budget').value,
        skill: document.getElementById('skill').value,
        college: document.getElementById('college').value
    };

    // UI State: Loading
    document.getElementById('loadingSection').classList.remove('d-none');
    document.getElementById('resultsSection').classList.add('d-none');
    document.getElementById('generateBtn').disabled = true;

    try {
        const response = await fetch('/generate', {
            method: 'POST',
            headers: { 'Content-Type': 'application/json' },
            body: JSON.stringify(formData)
        });

        const data = await response.json();

        if (data.projects) {
            displayProjects(data.projects);
            document.getElementById('resultsSection').classList.remove('d-none');
        } else {
            alert('Error generating projects. Please try again.');
        }
    } catch (error) {
        console.error('Error:', error);
        alert('Something went wrong.');
    } finally {
        document.getElementById('loadingSection').classList.add('d-none');
        document.getElementById('generateBtn').disabled = false;
    }
});

function displayProjects(projects) {
    const container = document.getElementById('projectCardsContainer');
    container.innerHTML = '';

    projects.forEach((project, index) => {
        const filesData = typeof project.files === 'string' ? JSON.parse(project.files) : project.files;
        const sensors = project.sensors_used ? project.sensors_used.split(',') : [];

        const cardCol = document.createElement('div');
        cardCol.className = 'col-md-6 col-lg-4 project-card';

        cardCol.innerHTML = `
            <div class="glass-card h-100 d-flex flex-column">
                <div class="mb-3">
                    <span class="badge-premium mb-2 d-inline-block">${project.domain}</span>
                    <h4 class="fw-bold">${project.name}</h4>
                </div>
                <p class="text-muted small flex-grow-1">${project.description}</p>
                <div class="my-3">
                    <h6><i class="fas fa-microchip me-2 gradient-text"></i>Sensors</h6>
                    <div class="d-flex flex-wrap gap-2">
                        ${sensors.map(s => `<span class="badge bg-dark border border-secondary">${s.trim()}</span>`).join('')}
                    </div>
                </div>
                <div class="cost-chart-container mb-3 text-center">
                    <canvas id="chart-${index}"></canvas>
                </div>
                <div class="mt-auto d-grid">
                    <a href="/project/${project.id}" class="btn btn-premium btn-sm">
                        <i class="fas fa-eye me-1"></i>View Details
                    </a>
                </div>
            </div>
        `;

        container.appendChild(cardCol);

        // Render Chart.js for cost
        setTimeout(() => {
            renderCostChart(`chart-${index}`, filesData.cost_breakdown || { "Sensors": 500, "MCU": 800, "Other": 200 });
        }, 100);
    });
}

// Template Interactivity
document.addEventListener('click', (e) => {
    if (e.target.classList.contains('try-template-btn')) {
        const domain = e.target.getAttribute('data-domain');
        const name = e.target.getAttribute('data-name');

        // Scroll to form
        document.getElementById('generatorForm').scrollIntoView({ behavior: 'smooth' });

        // Find matching option in select
        const domainSelect = document.getElementById('domain');
        let matched = false;

        for (let i = 0; i < domainSelect.options.length; i++) {
            if (domain.includes(domainSelect.options[i].value) || domainSelect.options[i].value.includes(domain)) {
                domainSelect.selectedIndex = i;
                matched = true;
                break;
            }
        }

        if (!matched) {
            domainSelect.value = 'IoT'; // Default fallback
        }

        // Visual feedback
        const glassCard = document.querySelector('.glass-card');
        glassCard.style.boxShadow = '0 0 30px rgba(102, 126, 234, 0.5)';
        setTimeout(() => {
            glassCard.style.boxShadow = '';
        }, 1000);
    }
});

function renderCostChart(canvasId, costData) {
    const ctx = document.getElementById(canvasId).getContext('2d');
    const labels = Object.keys(costData).filter(k => k.toLowerCase() !== 'total');
    const values = labels.map(l => costData[l]);

    new Chart(ctx, {
        type: 'doughnut',
        data: {
            labels: labels,
            datasets: [{
                data: values,
                backgroundColor: [
                    '#667eea', '#764ba2', '#ff9a9e', '#fecfef', '#48bb78'
                ],
                borderWidth: 0
            }]
        },
        options: {
            responsive: true,
            maintainAspectRatio: false,
            plugins: {
                legend: {
                    position: 'bottom',
                    labels: { color: '#fff', font: { size: 10 } }
                }
            }
        }
    });
}
