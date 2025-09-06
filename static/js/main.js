// JavaScript personalizado para la aplicación Flask

document.addEventListener('DOMContentLoaded', function() {

    // Auto-dismiss alerts después de 5 segundos
    const alerts = document.querySelectorAll('.alert');
    alerts.forEach(alert => {
        setTimeout(() => {
            if (alert.querySelector('.btn-close')) {
                alert.querySelector('.btn-close').click();
            }
        }, 5000);
    });

    // Console log para desarrollo
    console.log('🚀 Aplicación Flask cargada correctamente');
});
