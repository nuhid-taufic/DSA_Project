document.addEventListener('DOMContentLoaded', () => {
    const analyzeBtn = document.getElementById('analyze-btn');
    const loadingEl = document.getElementById('loading');
    const errorEl = document.getElementById('error-msg');
    const resultsEl = document.getElementById('results');

    // Graph global variables
    let cy = null;
    let currentBfsData = null;
    let currentDfsData = null;

    analyzeBtn.addEventListener('click', async () => {
        const patientDna = document.getElementById('patient-dna').value.trim();
        const markerPattern = document.getElementById('marker-pattern').value.trim();

        if (!patientDna) {
            showError("Please enter a Patient DNA sequence.");
            return;
        }

        // Reset UI state
        errorEl.classList.add('hidden');
        resultsEl.classList.add('hidden');
        loadingEl.classList.remove('hidden');
        analyzeBtn.disabled = true;

        try {
            // Note: The Django backend must be running and have CORS configured properly
            // for this fetch request to succeed from a different origin.
            const response = await fetch('http://localhost:8000/api/analyze-dna/', {
                method: 'POST',
                headers: {
                    'Content-Type': 'application/json',
                },
                body: JSON.stringify({
                    patient_dna: patientDna,
                    marker_pattern: markerPattern
                })
            });

            if (!response.ok) {
                const errorData = await response.json();
                throw new Error(errorData.error || `Server error: ${response.status}`);
            }

            const data = await response.json();
            renderResults(data);
            
            resultsEl.classList.remove('hidden');
        } catch (err) {
            // Check for network/CORS error specifically to give a helpful hint
            if (err.message.includes('Failed to fetch') || err.message.includes('NetworkError')) {
                showError("Network Error. Please ensure the Django backend is running at http://localhost:8000 and django-cors-headers is configured.");
            } else {
                showError(err.message);
            }
        } finally {
            loadingEl.classList.add('hidden');
            analyzeBtn.disabled = false;
        }
    });

    function showError(msg) {
        errorEl.textContent = msg;
        errorEl.classList.remove('hidden');
    }

    function renderResults(data) {
        const analysis = data.analysis_results;

        // 1. Render Needleman-Wunsch Matrix
        const alignmentsContainer = document.getElementById('alignments-container');
        alignmentsContainer.innerHTML = '';
        
        analysis.alignments_from_queue.forEach(aln => {
            const card = document.createElement('div');
            card.className = 'card alignment-card';
            
            let html = `
                <div class="alignment-header">
                    <h3>${aln.virus_id}</h3>
                    <div class="score-badge">Similarity: ${aln.similarity_percentage}% | Score: ${aln.score}</div>
                </div>
                <div class="matrix-container">
                    <div class="matrix-row">
            `;
            
            // Build Patient Row
            for (let i = 0; i < aln.patient_alignment.length; i++) {
                let pChar = aln.patient_alignment[i];
                let vChar = aln.virus_alignment[i];
                let cellClass = getCellClass(pChar, vChar);
                html += `<div class="matrix-cell ${cellClass}">${pChar}</div>`;
            }
            
            html += `</div><div class="matrix-row">`;
            
            // Build Virus Row
            for (let i = 0; i < aln.virus_alignment.length; i++) {
                let pChar = aln.patient_alignment[i];
                let vChar = aln.virus_alignment[i];
                let cellClass = getCellClass(pChar, vChar);
                html += `<div class="matrix-cell ${cellClass}">${vChar}</div>`;
            }
            
            html += `</div></div>`;
            card.innerHTML = html;
            alignmentsContainer.appendChild(card);
        });

        // 2. Render KMP Results
        document.getElementById('kmp-marker').textContent = analysis.pattern_matching.marker_searched;
        const indicesContainer = document.getElementById('kmp-indices');
        indicesContainer.innerHTML = '';
        
        if (analysis.pattern_matching.match_indices.length === 0) {
            indicesContainer.innerHTML = '<span class="tag" style="background:var(--mismatch-bg); color:var(--mismatch-text);">No matches found</span>';
        } else {
            analysis.pattern_matching.match_indices.forEach(idx => {
                const tag = document.createElement('span');
                tag.className = 'tag';
                tag.textContent = `Index ${idx}`;
                indicesContainer.appendChild(tag);
            });
        }

        // 3. Render Graph Results using Mock Data
        const mockElements = [
            { data: { id: 'Original-Strain', label: 'Original-Strain', dna: 'ATCGATCG', parent_strain: null } },
            { data: { id: 'Variant-A', label: 'Variant-A', dna: 'ATCGTTCG', parent_strain: 'Original-Strain' } },
            { data: { id: 'Variant-A1', label: 'Variant-A1', dna: 'ATCGTTCA', parent_strain: 'Variant-A' } },
            { data: { id: 'Variant-A2', label: 'Variant-A2', dna: 'AACGTTCG', parent_strain: 'Variant-A' } },
            { data: { id: 'Variant-A2.1', label: 'Variant-A2.1', dna: 'AACGTCCG', parent_strain: 'Variant-A2' } },
            { data: { id: 'Variant-B', label: 'Variant-B', dna: 'ATCCATCG', parent_strain: 'Original-Strain' } },
            { data: { source: 'Original-Strain', target: 'Variant-A' } },
            { data: { source: 'Variant-A', target: 'Variant-A1' } },
            { data: { source: 'Variant-A', target: 'Variant-A2' } },
            { data: { source: 'Variant-A2', target: 'Variant-A2.1' } },
            { data: { source: 'Original-Strain', target: 'Variant-B' } }
        ];
        
        if (cy) {
            cy.destroy();
        }
        
        cy = cytoscape({
            container: document.getElementById('network-graph'),
            elements: mockElements,
            style: [
                {
                    selector: 'node',
                    style: {
                        'label': 'data(label)',
                        'shape': 'round-rectangle',
                        'background-color': '#dcfce7',
                        'border-width': 2,
                        'border-color': '#166534',
                        'color': '#166534',
                        'text-valign': 'center',
                        'text-halign': 'center',
                        'font-size': '14px',
                        'font-family': 'Inter, sans-serif',
                        'font-weight': '600',
                        'width': 'label',
                        'height': 'label',
                        'padding': '14px',
                        'text-margin-y': 0
                    }
                },
                {
                    selector: 'edge',
                    style: {
                        'width': 2,
                        'line-color': '#cbd5e1',
                        'target-arrow-color': '#cbd5e1',
                        'target-arrow-shape': 'triangle',
                        'curve-style': 'bezier'
                    }
                },
                // Custom classes for BFS/DFS highlights
                {
                    selector: '.bfs-highlight',
                    style: {
                        'background-color': '#bbf7d0',
                        'border-color': '#15803d',
                        'color': '#15803d'
                    }
                },
                {
                    selector: '.dfs-highlight',
                    style: {
                        'background-color': '#dbeafe',
                        'border-color': '#1e40af',
                        'color': '#1e40af'
                    }
                },
                {
                    selector: '.dfs-edge-highlight',
                    style: {
                        'line-color': '#1e40af',
                        'target-arrow-color': '#1e40af',
                        'width': 3
                    }
                }
            ],
            layout: {
                name: 'breadthfirst',
                directed: true,
                padding: 30,
                spacingFactor: 1.25,
                avoidOverlap: true
            },
            userZoomingEnabled: true,
            userPanningEnabled: true,
            boxSelectionEnabled: false
        });
        
        // Tap event for Interactive Info-Panel
        cy.on('tap', 'node', function(evt) {
            const node = evt.target;
            const data = node.data();
            
            document.getElementById('info-panel').style.display = 'block';
            document.getElementById('panel-title').textContent = 'Strain: ' + data.label;
            
            const nodeDnaEl = document.getElementById('panel-node-dna');
            const parentDnaEl = document.getElementById('panel-parent-dna');
            const parentContainer = document.getElementById('panel-parent-dna-container');
            
            nodeDnaEl.innerHTML = '';
            parentDnaEl.innerHTML = '';
            
            const nodeDna = data.dna;
            
            if (data.parent_strain) {
                parentContainer.style.display = 'block';
                const parentNode = cy.getElementById(data.parent_strain);
                const parentDna = parentNode.data('dna');
                
                for (let i = 0; i < parentDna.length; i++) {
                    const pBlock = document.createElement('div');
                    pBlock.className = 'dna-block';
                    pBlock.textContent = parentDna[i];
                    parentDnaEl.appendChild(pBlock);
                    
                    const cBlock = document.createElement('div');
                    cBlock.className = 'dna-block';
                    cBlock.textContent = nodeDna[i] || '';
                    if (nodeDna[i] !== parentDna[i]) {
                        cBlock.classList.add('mutated');
                    }
                    nodeDnaEl.appendChild(cBlock);
                }
            } else {
                parentContainer.style.display = 'none';
                for (let i = 0; i < nodeDna.length; i++) {
                    const cBlock = document.createElement('div');
                    cBlock.className = 'dna-block';
                    cBlock.textContent = nodeDna[i];
                    nodeDnaEl.appendChild(cBlock);
                }
            }
        });
    }
    
    // Graph Interaction Buttons
    document.getElementById('btn-reset').addEventListener('click', () => {
        if (!cy) return;
        cy.elements().removeClass('bfs-highlight dfs-highlight dfs-edge-highlight');
        document.getElementById('info-panel').style.display = 'none';
    });

    document.getElementById('btn-bfs').addEventListener('click', () => {
        if (!cy) return;
        cy.elements().removeClass('bfs-highlight dfs-highlight dfs-edge-highlight');
        
        const root = cy.getElementById('Original-Strain');
        if (root.empty()) return;
        
        cy.elements().bfs({
            roots: root,
            visit: function(v, e, u, i, depth) {
                setTimeout(() => {
                    v.addClass('bfs-highlight');
                    if (e) {
                        e.addClass('bfs-highlight');
                    }
                }, i * 600);
            },
            directed: true
        });
    });
    
    document.getElementById('btn-dfs').addEventListener('click', () => {
        if (!cy) return;
        cy.elements().removeClass('bfs-highlight dfs-highlight dfs-edge-highlight');
        
        const root = cy.getElementById('Original-Strain');
        if (root.empty()) return;
        
        let index = 0;
        cy.elements().dfs({
            roots: root,
            visit: function(v, e, u, i, depth) {
                setTimeout(() => {
                    v.addClass('dfs-highlight');
                    if (e) {
                        e.addClass('dfs-edge-highlight');
                    }
                }, index * 600);
                index++;
            },
            directed: true
        });
    });

    function getCellClass(char1, char2) {
        if (char1 === '-' || char2 === '-') return 'gap';
        if (char1 === char2) return 'match';
        return 'mismatch';
    }
});
