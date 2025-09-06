# Aplicación Flask Simple

Un esqueleto básico de aplicación Flask con estructura organizada, templates HTML, formularios y navegación.

## 🚀 Características

- ✅ Estructura organizada con blueprints
- ✅ Sistema de configuración modular
- ✅ Templates HTML con Bootstrap 5
- ✅ Navegación responsive
- ✅ Mensajes flash para feedback
- ✅ Formularios con validación
- ✅ Rutas dinámicas
- ✅ Archivos estáticos (CSS/JS)
- ✅ Diseño moderno y responsive

## 📁 Estructura del Proyecto

```
clase3/
├── app.py                 # Archivo principal de la aplicación
├── config.py             # Configuraciones
├── routes.py             # Definición de rutas
├── templates/            # Plantillas HTML
│   ├── base.html         # Template base
│   ├── index.html        # Página de inicio
│   ├── about.html        # Página acerca de
│   ├── contact.html      # Formulario de contacto
│   └── hello.html        # Ruta dinámica
├── static/               # Archivos estáticos
│   ├── css/
│   │   └── style.css     # Estilos personalizados
│   └── js/
│       └── main.js       # JavaScript personalizado
├── venv/                 # Entorno virtual
└── requirements.txt      # Dependencias
```

## 🛠️ Instalación y Configuración

### 1. Activar el entorno virtual
```bash
source venv/bin/activate
```

### 2. Instalar dependencias
```bash
pip install -r venv/requirements.txt
```

### 3. Ejecutar la aplicación
```bash
python app.py
```

La aplicación estará disponible en: `http://localhost:5000`

## 📋 Rutas Disponibles

- `/` - Página de inicio
- `/about` - Página acerca de
- `/contact` - Formulario de contacto
- `/hello/<nombre>` - Ruta dinámica (ejemplo: `/hello/Mundo`)

## 🎨 Personalización

### Agregar nuevas rutas
1. Edita `routes.py` para agregar nuevas funciones de vista
2. Crea templates correspondientes en `templates/`
3. Actualiza la navegación en `base.html`

### Modificar estilos
- Edita `static/css/style.css` para personalizar la apariencia
- Los templates usan Bootstrap 5 para el diseño base

### Configuración
- Modifica `config.py` para cambiar configuraciones
- Variables de entorno soportadas:
  - `SECRET_KEY` - Clave secreta para sesiones
  - `DATABASE_URL` - URL de base de datos (opcional)

## 🔧 Desarrollo

### Modo Debug
La aplicación está configurada para ejecutarse en modo debug por defecto. Para producción:

1. Cambia `DEBUG = False` en `config.py`
2. Establece una `SECRET_KEY` segura
3. Configura variables de entorno apropiadas

### Agregar Base de Datos
Para agregar una base de datos:

1. Instala Flask-SQLAlchemy: `pip install Flask-SQLAlchemy`
2. Configura la URL en `config.py`
3. Inicializa la base de datos en `app.py`

## 📝 Próximos Pasos

- [ ] Agregar autenticación de usuarios
- [ ] Implementar base de datos
- [ ] Agregar API endpoints
- [ ] Implementar tests
- [ ] Configurar deployment

## 🤝 Contribuir

1. Fork el proyecto
2. Crea una rama para tu feature (`git checkout -b feature/nueva-caracteristica`)
3. Commit tus cambios (`git commit -am 'Agregar nueva característica'`)
4. Push a la rama (`git push origin feature/nueva-caracteristica`)
5. Abre un Pull Request

## 📄 Licencia

Este proyecto está bajo la Licencia MIT. Ver el archivo `LICENSE` para más detalles.
