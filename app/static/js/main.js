// Funcionalidades principales de Sin Miedo

document.addEventListener('DOMContentLoaded', function() {
    
    // === MODO CAMUFLAJE ===
    const btnCamuflaje = document.getElementById('btn-camuflaje');
    let camuflajeActivo = false;
    
    if (btnCamuflaje) {
        btnCamuflaje.addEventListener('click', function() {
            camuflajeActivo = !camuflajeActivo;
            document.body.classList.toggle('camuflaje-activo');
            
            if (camuflajeActivo) {
                // Cambiar a modo noticias
                document.querySelector('main').innerHTML = `
                    <div class="container mt-5">
                        <h1>Noticias de El Alto</h1>
                        <div class="row">
                            <div class="col-md-4">
                                <div class="card">
                                    <div class="card-body">
                                        <h5>Proyecto de desarrollo urbano</h5>
                                        <p class="text-muted">La alcaldía presenta nuevo plan...</p>
                                    </div>
                                </div>
                            </div>
                            <div class="col-md-4">
                                <div class="card">
                                    <div class="card-body">
                                        <h5>Clima para hoy</h5>
                                        <p class="text-muted">Temperatura máxima 18°C...</p>
                                    </div>
                                </div>
                            </div>
                            <div class="col-md-4">
                                <div class="card">
                                    <div class="card-body">
                                        <h5>Actividades culturales</h5>
                                        <p class="text-muted">Eventos en la plaza principal...</p>
                                    </div>
                                </div>
                            </div>
                        </div>
                    </div>
                `;
                this.innerHTML = '<i class="fas fa-eye"></i>';
                this.title = 'Salir del modo camuflaje';
            } else {
                location.reload();
            }
        });
    }
    
    // === TEXTO GRANDE ===
    const btnTextoGrande = document.getElementById('btn-texto-grande');
    let textoGrande = false;
    
    if (btnTextoGrande) {
        btnTextoGrande.addEventListener('click', function() {
            textoGrande = !textoGrande;
            document.body.classList.toggle('texto-grande');
            this.classList.toggle('active');
        });
    }
    
    // === VALIDACIÓN DE FORMULARIOS ===
    const forms = document.querySelectorAll('form');
    forms.forEach(form => {
        form.addEventListener('submit', function(e) {
            const inputs = this.querySelectorAll('[required]');
            let valid = true;
            
            inputs.forEach(input => {
                if (!input.value.trim()) {
                    input.classList.add('is-invalid');
                    valid = false;
                } else {
                    input.classList.remove('is-invalid');
                }
            });
            
            if (!valid) {
                e.preventDefault();
                alert('Por favor completa todos los campos requeridos');
            }
        });
    });
    
    // === AUTO-CERRAR ALERTAS ===
    const alerts = document.querySelectorAll('.alert');
    alerts.forEach(alert => {
        setTimeout(() => {
            const closeBtn = alert.querySelector('.btn-close');
            if (closeBtn) {
                closeBtn.click();
            }
        }, 5000);
    });
    
    // === CONFIRMAR ELIMINACIÓN ===
    const deleteButtons = document.querySelectorAll('.btn-delete');
    deleteButtons.forEach(btn => {
        btn.addEventListener('click', function(e) {
            if (!confirm('¿Estás seguro de eliminar este elemento?')) {
                e.preventDefault();
            }
        });
    });
    
    console.log('Sin Miedo - Plataforma de Seguridad Ciudadana');
});