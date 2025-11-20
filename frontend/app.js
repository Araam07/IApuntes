// ========== VARIABLES GLOBALES ==========
let historialData = [];
let apunteActual = null;
let apuntesCargados = [];
const API_BASE_URL = 'http://10.14.16.35:8000'; 

// ========== FUNCIONES PRINCIPALES ==========

// Generar apuntes
document.getElementById('apuntesForm').addEventListener('submit', async function(e) {
    e.preventDefault();
    
    const btn = document.getElementById('generarBtn');
    const resultadoDiv = document.getElementById('resultado');
    const tema = document.getElementById('tema').value;
    const contexto = document.getElementById('contexto').value;
    const materia = document.getElementById('materia').value;
    const nivel = document.getElementById('nivel').value;
    
    // Mostrar loading
    btn.disabled = true;
    btn.innerHTML = '<i class="fas fa-spinner fa-spin"></i> Generando...';
    resultadoDiv.innerHTML = `
        <div class="loading">
            <div class="loading-spinner"></div>
            <p>Consultando a la IA...</p>
        </div>
    `;
    
    try {
        const response = await fetch('http://10.14.16.35:8000/generar-apuntes', {
            method: 'POST',
            headers: {
                'Content-Type': 'application/json',
            },
            body: JSON.stringify({
                tema: tema,
                contexto: contexto,
                materia: materia,
                nivel_dificultad: nivel
            })
        });
        
        const data = await response.json();
        
        if (response.ok) {
            // Convertir markdown a HTML
            const apuntesHTML = marked.parse(data.apuntes);
            
            // Mostrar resultado
            resultadoDiv.innerHTML = `
                <div class="success">
                    <span><i class="fas fa-check-circle"></i> Apuntes generados en ${data.tiempo_procesamiento} segundos</span>
                    <button class="copy-btn" onclick="copiarApuntes()">
                        <i class="fas fa-copy"></i> Copiar
                    </button>
                </div>
                <div class="stats">
                    <div class="stat-item">
                        <div class="stat-label">Tema</div>
                        <div class="stat-value">${data.tema}</div>
                    </div>
                    <div class="stat-item">
                        <div class="stat-label">Materia</div>
                        <div class="stat-value">${data.materia}</div>
                    </div>
                    <div class="stat-item">
                        <div class="stat-label">Tiempo</div>
                        <div class="stat-value">${data.tiempo_procesamiento}s</div>
                    </div>
                </div>
                <div class="apuntes-rendered">${apuntesHTML}</div>
            `;
            
            // Guardar para poder copiar
            window.lastApuntes = data.apuntes;
            
            // Recargar historial automáticamente
            await cargarHistorialCompleto();
            
        } else {
            resultadoDiv.innerHTML = `
                <div class="error">
                    <i class="fas fa-exclamation-triangle"></i> Error: ${data.detail || 'Error desconocido'}
                </div>
            `;
        }
        
    } catch (error) {
        resultadoDiv.innerHTML = `
            <div class="error">
                <i class="fas fa-exclamation-triangle"></i> Error de conexión: ${error.message}
            </div>
        `;
    } finally {
        btn.disabled = false;
        btn.innerHTML = '<i class="fas fa-magic"></i> Generar Apuntes';
    }
});

// ========== SISTEMA DE PESTAÑAS ==========

// Cambiar entre pestañas
function cambiarPestaña(tabName) {
    // Actualizar botones
    document.querySelectorAll('.tab-button').forEach(btn => {
        btn.classList.remove('active');
    });
    document.querySelector(`[data-tab="${tabName}"]`).classList.add('active');
    
    // Actualizar contenido
    document.querySelectorAll('.tab-pane').forEach(pane => {
        pane.classList.remove('active');
    });
    document.getElementById(`tab-${tabName}`).classList.add('active');
    
    // Si cambiamos a historial, cargarlo
    if (tabName === 'historial') {
        cargarHistorialCompleto();
    }
}

// Cargar historial completo con nuevo formato
async function cargarHistorialCompleto() {
    try {
        const response = await fetch('http://10.14.16.35:8000/historial');
        if (!response.ok) throw new Error('Error al cargar historial');
        
        apuntesCargados = await response.json();
        mostrarListaHistorial();
        
    } catch (error) {
        console.error('Error:', error);
        alert('Error al cargar el historial: ' + error.message);
    }
}

// Mostrar lista de historial en el panel lateral
function mostrarListaHistorial() {
    const lista = document.getElementById('lista-historial');
    const contador = document.getElementById('contador-apuntes');
    
    contador.textContent = `${apuntesCargados.length} apuntes`;
    
    if (apuntesCargados.length === 0) {
        lista.innerHTML = `
            <div class="empty-state">
                <i class="fas fa-inbox"></i>
                <p>No hay apuntes en el historial</p>
            </div>
        `;
        return;
    }
    
    lista.innerHTML = apuntesCargados.map(apunte => `
        <div class="historial-item" data-id="${apunte.id}" onclick="seleccionarApunte(${apunte.id})">
            <div class="historial-item-header">
                <h4 class="historial-item-tema">${apunte.tema}</h4>
                <div class="historial-item-actions">
                    <button class="btn-item-action btn-export" onclick="event.stopPropagation(); exportarApunteRapido(${apunte.id}, 'txt')" title="Exportar como TXT">
                        <i class="fas fa-file-alt"></i>
                    </button>
                    <button class="btn-item-action btn-export" onclick="event.stopPropagation(); exportarApunteRapido(${apunte.id}, 'html')" title="Exportar como HTML">
                        <i class="fas fa-file-code"></i>
                    </button>
                    <button class="btn-item-action btn-delete" onclick="event.stopPropagation(); mostrarConfirmacionEliminar(${apunte.id})" title="Eliminar apunte">
                        <i class="fas fa-trash"></i>
                    </button>
                </div>
            </div>
            <div class="historial-item-meta">
                <span><i class="fas fa-book"></i> ${apunte.materia}</span>
                <span><i class="fas fa-clock"></i> ${apunte.tiempo_generacion}s</span>
            </div>
            <div class="historial-item-meta">
                <span><i class="fas fa-calendar"></i> ${new Date(apunte.fecha).toLocaleDateString()}</span>
            </div>
        </div>
    `).join('');
}

// Seleccionar apunte para verlo
// Seleccionar apunte para verlo
function seleccionarApunte(id) {
    const apunte = apuntesCargados.find(a => a.id === id);
    if (!apunte) return;
    
    // Actualizar estado visual
    document.querySelectorAll('.historial-item').forEach(item => {
        item.classList.remove('active');
    });
    document.querySelector(`[data-id="${id}"]`).classList.add('active');
    
    // Mostrar apunte en el panel principal
    mostrarApunteEnVista(apunte);
    apunteActual = apunte;
    
    // En móvil, cambiar a la vista de detalle automáticamente
    if (esMovil()) {
        const sidebar = document.querySelector('.historial-sidebar');
        const main = document.querySelector('.historial-main');
        const lista = document.querySelector('.historial-list');
        
        // Ocultar lista y mostrar detalle
        sidebar.style.maxHeight = '100vh';
        main.style.display = 'block';
        
        // Añadir botón de volver
        if (!document.querySelector('.btn-volver-lista')) {
            const btnVolver = document.createElement('button');
            btnVolver.className = 'btn-volver-lista action-btn';
            btnVolver.innerHTML = '<i class="fas fa-arrow-left"></i> Volver a la lista';
            btnVolver.onclick = function() {
                main.style.display = 'none';
                sidebar.style.maxHeight = '40vh';
                btnVolver.remove();
            };
            
            const apunteActions = document.querySelector('.apunte-actions');
            if (apunteActions) {
                apunteActions.appendChild(btnVolver);
            }
        }
        
        // Scroll al top del detalle
        main.scrollTo(0, 0);
    }
}

//Seleccionar formato de archivo
async function seleccionarFormatoExportacion() {
    return new Promise((resolve) => {
        const modal = document.createElement('div');
        modal.className = 'modal-confirm';
        modal.style.display = 'block';
        modal.innerHTML = `
            <div class="modal-confirm-content">
                <h3><i class="fas fa-download"></i> Exportar Apunte</h3>
                <p>Selecciona el formato de exportación para "<strong>${apunteActual.tema}</strong>"</p>
                <div class="format-options">
                    <button class="format-option" data-format="txt" onclick="seleccionarFormato('txt', this)">
                        <div class="format-icon">📄</div>
                        <div class="format-info">
                            <strong>TXT</strong>
                            <span>Texto plano</span>
                        </div>
                    </button>
                    <button class="format-option" data-format="html" onclick="seleccionarFormato('html', this)">
                        <div class="format-icon">🌐</div>
                        <div class="format-info">
                            <strong>HTML</strong>
                            <span>Página web</span>
                        </div>
                    </button>
                    <button class="format-option" data-format="pdf" onclick="seleccionarFormato('pdf', this)" disabled>
                        <div class="format-icon">📊</div>
                        <div class="format-info">
                            <strong>PDF</strong>
                            <span>Próximamente</span>
                        </div>
                    </button>
                </div>
                <div class="modal-actions">
                    <button class="btn-cancel" onclick="cerrarModalExportacion()">Cancelar</button>
                </div>
            </div>
        `;
        
        document.body.appendChild(modal);
        
        // Guardar resolve para usarlo después
        window.exportResolve = resolve;
    });
}

function seleccionarFormato(formato, btn) {
    // Remover selección anterior
    document.querySelectorAll('.format-option').forEach(option => {
        option.classList.remove('selected');
    });
    
    // Marcar como seleccionado
    btn.classList.add('selected');
    
    // Cerrar modal después de un breve delay y retornar el formato
    setTimeout(() => {
        if (window.exportResolve) {
            window.exportResolve(formato);
            window.exportResolve = null;
        }
        cerrarModalExportacion();
    }, 300);
}

function cerrarModalExportacion() {
    const modal = document.querySelector('.modal-confirm');
    if (modal) modal.remove();
    
    if (window.exportResolve) {
        window.exportResolve(null);
        window.exportResolve = null;
    }
}

function descargarArchivo(contenido, nombreArchivo, formato) {
    let blob;
    
    if (formato === 'pdf') {
        // Convertir base64 a blob para PDF
        const byteCharacters = atob(contenido);
        const byteNumbers = new Array(byteCharacters.length);
        for (let i = 0; i < byteCharacters.length; i++) {
            byteNumbers[i] = byteCharacters.charCodeAt(i);
        }
        const byteArray = new Uint8Array(byteNumbers);
        blob = new Blob([byteArray], { type: 'application/pdf' });
    } else {
        // Texto plano para TXT y HTML
        blob = new Blob([contenido], { 
            type: formato === 'html' ? 'text/html' : 'text/plain' 
        });
    }
    
    const url = window.URL.createObjectURL(blob);
    const link = document.createElement('a');
    link.href = url;
    link.download = nombreArchivo;
    document.body.appendChild(link);
    link.click();
    document.body.removeChild(link);
    window.URL.revokeObjectURL(url);
    
    mostrarNotificacion('✅ Apuntes exportados correctamente', 'success');
}

// Función para mostrar notificaciones
function mostrarNotificacion(mensaje, tipo = 'info') {
    // Crear elemento de notificación
    const notificacion = document.createElement('div');
    notificacion.className = `notificacion notificacion-${tipo}`;
    notificacion.innerHTML = `
        <div class="notificacion-contenido">
            <span class="notificacion-mensaje">${mensaje}</span>
            <button class="notificacion-cerrar" onclick="this.parentElement.parentElement.remove()">
                <i class="fas fa-times"></i>
            </button>
        </div>
    `;
    
    // Añadir al DOM
    document.body.appendChild(notificacion);
    
    // Auto-eliminar después de 4 segundos
    setTimeout(() => {
        if (notificacion.parentElement) {
            notificacion.remove();
        }
    }, 4000);
}

// Mostrar apunte en el panel de vista
function mostrarApunteEnVista(apunte) {
    const vista = document.getElementById('vista-apunte');
    const apuntesHTML = marked.parse(apunte.apuntes);
    
    vista.innerHTML = `
        <div class="apunte-header">
            <h2>${apunte.tema}</h2>
            <div class="apunte-meta">
                <span class="meta-item"><i class="fas fa-book"></i> ${apunte.materia}</span>
                <span class="meta-item"><i class="fas fa-calendar"></i> ${new Date(apunte.fecha).toLocaleString()}</span>
                <span class="meta-item"><i class="fas fa-clock"></i> ${apunte.tiempo_generacion} segundos</span>
            </div>
        </div>
        <div class="apunte-content apuntes-rendered">
            ${apuntesHTML}
        </div>
        <div class="apunte-actions">
            <button class="action-btn" onclick="copiarApuntes()">
                <i class="fas fa-copy"></i> Copiar
            </button>
            <button class="action-btn" onclick="exportarApunte()">
                <i class="fas fa-download"></i> Exportar
            </button>
        </div>
    `;
    
    window.lastApuntes = apunte.apuntes;
}

// ========== SISTEMA DE ELIMINACIÓN ==========

// Mostrar modal de confirmación para eliminar
function mostrarConfirmacionEliminar(id) {
    const apunte = apuntesCargados.find(a => a.id === id);
    if (!apunte) return;
    
    const modal = document.createElement('div');
    modal.className = 'modal-confirm';
    modal.style.display = 'block';
    modal.innerHTML = `
        <div class="modal-confirm-content">
            <h3><i class="fas fa-exclamation-triangle"></i> Confirmar eliminación</h3>
            <p>¿Estás seguro de que quieres eliminar el apunte "<strong>${apunte.tema}</strong>"? Esta acción no se puede deshacer.</p>
            <div class="modal-actions">
                <button class="btn-cancel" onclick="cerrarModal(this)">Cancelar</button>
                <button class="btn-confirm" onclick="confirmarEliminacion(${id}, this)">Eliminar definitivamente</button>
            </div>
        </div>
    `;
    
    document.body.appendChild(modal);
}

function cerrarModal(btn) {
    const modal = btn.closest('.modal-confirm');
    modal.remove();
}

async function confirmarEliminacion(id, btn) {
    btn.disabled = true;
    btn.innerHTML = '<i class="fas fa-spinner fa-spin"></i> Eliminando...';
    
    try {
        const response = await fetch(`http://10.14.16.35:8000/historial/${id}`, {
            method: 'DELETE'
        });
        
        if (!response.ok) throw new Error('Error al eliminar');
        
        // Recargar la lista
        await cargarHistorialCompleto();
        
        // Limpiar vista si el apunte eliminado era el que se estaba viendo
        if (apunteActual && apunteActual.id === id) {
            document.getElementById('vista-apunte').innerHTML = `
                <div class="empty-view">
                    <i class="fas fa-file-invoice"></i>
                    <h3>Selecciona un apunte</h3>
                    <p>Haz clic en cualquier apunte de la lista para verlo aquí</p>
                </div>
            `;
            apunteActual = null;
        }
        
        cerrarModal(btn);
        
    } catch (error) {
        console.error('Error eliminando:', error);
        alert('Error al eliminar el apunte: ' + error.message);
        btn.disabled = false;
        btn.innerHTML = 'Eliminar definitivamente';
    }
}

// ========== FUNCIONES UTILITARIAS ==========

// Copiar apuntes al portapapeles
function copiarApuntes() {
    if (window.lastApuntes) {
        navigator.clipboard.writeText(window.lastApuntes).then(() => {
            // Mostrar feedback temporal
            const btn = event.target.closest('button');
            const originalHTML = btn.innerHTML;
            btn.innerHTML = '<i class="fas fa-check"></i> Copiado!';
            setTimeout(() => {
                btn.innerHTML = originalHTML;
            }, 2000);
        });
    } else {
        alert('No hay apuntes para copiar');
    }
}

// Función de exportación (placeholder)
async function exportarApunteRapido(idApunte, formato) {
    try {
        const apunte = apuntesCargados.find(a => a.id === idApunte);
        if (!apunte) {
            mostrarNotificacion('❌ Apunte no encontrado', 'error');
            return;
        }

        const response = await fetch(`${API_BASE_URL}/exportar-apuntes`, {
            method: 'POST',
            headers: {
                'Content-Type': 'application/json',
            },
            body: JSON.stringify({
                id_apunte: idApunte,
                formato: formato,
                incluir_metadata: true
            })
        });

        if (!response.ok) throw new Error('Error en exportación');
        
        const data = await response.json();
        descargarArchivo(data.contenido, data.nombre_archivo, data.formato);
        
    } catch (error) {
        console.error('Error exportando:', error);
        mostrarNotificacion('❌ Error al exportar apuntes', 'error');
    }
}

async function exportarApunte() {
    if (!apunteActual) {
        mostrarNotificacion('❌ No hay apunte seleccionado para exportar', 'error');
        return;
    }
    
    try {
        // Mostrar opciones de formato
        const formato = await seleccionarFormatoExportacion();
        if (!formato) return;
        
        const response = await fetch(`${API_BASE_URL}/exportar-apuntes`, {
            method: 'POST',
            headers: {
                'Content-Type': 'application/json',
            },
            body: JSON.stringify({
                id_apunte: apunteActual.id,
                formato: formato,
                incluir_metadata: true
            })
        });

        if (!response.ok) throw new Error('Error en exportación');
        
        const data = await response.json();
        descargarArchivo(data.contenido, data.nombre_archivo, data.formato);
        
    } catch (error) {
        console.error('Error exportando:', error);
        mostrarNotificacion('❌ Error al exportar apuntes', 'error');
    }
}

// Función de debug
function debugBotones() {
    console.log("=== DEBUG BOTONES HISTORIAL ===");
    console.log("1. Verificando funciones...");
    console.log(" - cargarHistorialCompleto existe:", typeof cargarHistorialCompleto);
    console.log(" - mostrarListaHistorial existe:", typeof mostrarListaHistorial);
    console.log(" - seleccionarApunte existe:", typeof seleccionarApunte);
    console.log(" - eliminarApunte existe:", typeof eliminarApunte);
    
    console.log("2. Verificando datos...");
    console.log(" - apuntesCargados:", apuntesCargados);
    console.log(" - apunteActual:", apunteActual);
}

// Función para exportar apuntes
async function exportarApuntes(idApunte, formato) {
    try {
        const response = await fetch(`${API_BASE_URL}/exportar-apuntes`, {
            method: 'POST',
            headers: { 'Content-Type': 'application/json' },
            body: JSON.stringify({
                id_apunte: idApunte,
                formato: formato,
                incluir_metadata: true
            })
        });

        if (!response.ok) throw new Error('Error en exportación');
        
        const data = await response.json();
        descargarArchivo(data.contenido, data.nombre_archivo, data.formato);
        
    } catch (error) {
        console.error('Error exportando:', error);
        mostrarNotificacion('❌ Error al exportar apuntes', 'error');
    }
}

// Función para descargar archivo


// ========== INICIALIZACIÓN ==========

// Inicializar eventos al cargar la página
document.addEventListener('DOMContentLoaded', function() {
    // Event listeners para pestañas
    document.querySelectorAll('.tab-button').forEach(btn => {
        btn.addEventListener('click', () => {
            cambiarPestaña(btn.dataset.tab);
        });
    });
    
    // Cargar historial al inicio
    setTimeout(() => cargarHistorialCompleto(), 1000);
    
    console.log('🚀 Aplicación cargada correctamente');
});

// ========== DETECCIÓN Y MEJORAS PARA MÓVIL ==========
function esMovil() {
    return window.innerWidth <= 768 || /Android|webOS|iPhone|iPad|iPod|BlackBerry|IEMobile|Opera Mini/i.test(navigator.userAgent);
}

function aplicarMejorasMovil() {
    if (esMovil()) {
        console.log("📱 Modo móvil detectado - aplicando mejoras");
        
        // Añadir clase CSS para móvil
        document.body.classList.add('modo-movil');
        
        // Mejorar usabilidad táctil
        document.querySelectorAll('.historial-item').forEach(item => {
            item.style.cursor = 'pointer';
        });
        
        // Optimizar para touch
        document.addEventListener('touchstart', function() {}, { passive: true });
    }
}

// Aplicar mejoras al cargar la página
document.addEventListener('DOMContentLoaded', function() {
    aplicarMejorasMovil();
    
    // Re-aplicar en redimensionamiento
    window.addEventListener('resize', aplicarMejorasMovil);
});

// Función para cambiar entre vistas en móvil
function toggleVistaHistorial() {
    if (esMovil()) {
        const sidebar = document.querySelector('.historial-sidebar');
        const main = document.querySelector('.historial-main');
        
        if (sidebar.style.display !== 'none') {
            // Ocultar lista, mostrar detalle
            sidebar.style.display = 'none';
            main.style.display = 'block';
        } else {
            // Mostrar lista, ocultar detalle
            sidebar.style.display = 'block';
            main.style.display = 'none';
        }
    }
}