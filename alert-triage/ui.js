const filters = document.querySelector('#filters');
const output = document.querySelector('#alerts');
const feedback = document.querySelector('#feedback');
const statuses = {open: 'Aberto', investigating: 'Em investigação', closed: 'Encerrado'};

async function render() {
    const response = await fetch('/alerts?' + new URLSearchParams(new FormData(filters)));
    if (!response.ok) throw new Error('Falha ao consultar alertas');
    const alerts = await response.json();
    output.replaceChildren();
    feedback.textContent = alerts.length + ' alerta(s)';
    for (const alert of alerts) {
        const form = document.createElement('form');
        const heading = document.createElement('h2');
        heading.textContent = alert.dimension + ' — ' + alert.value;
        const evidence = document.createElement('p');
        evidence.textContent = alert.timestamp + ' — Linhas: ' + alert.evidence;
        const status = document.createElement('select');
        status.setAttribute('aria-label', 'Status');
        for (const [key, label] of Object.entries(statuses)) status.add(new Option(label, key));
        status.value = alert.status;
        const notes = document.createElement('textarea');
        notes.setAttribute('aria-label', 'Observações');
        notes.value = alert.notes;
        notes.maxLength = 2000;
        const save = document.createElement('button');
        save.textContent = 'Salvar análise';
        form.append(heading, evidence, status, notes, save);
        form.addEventListener('submit', async event => {
            event.preventDefault();
            try {
                const result = await fetch('/alerts', {
                    method: 'POST', headers: {'Content-Type': 'application/json'},
                    body: JSON.stringify({id: alert.id, status: status.value, notes: notes.value})
                });
                feedback.textContent = result.ok ? 'Análise salva.' : 'Falha ao salvar.';
            } catch { feedback.textContent = 'Falha ao conectar.'; }
        });
        output.append(form);
    }
}
function refresh() { render().catch(error => { feedback.textContent = error.message; }); }
filters.addEventListener('submit', event => { event.preventDefault(); refresh(); });
refresh();
