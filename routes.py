from flask import Blueprint, render_template, request, flash, redirect, url_for
from storage import TaskStorage

# Create blueprint
main_bp = Blueprint('main', __name__)

# Inicializar almacenamiento de tareas
task_storage = TaskStorage()

@main_bp.route('/')
def index():
    """Home page with task list and form"""
    tasks = task_storage.get_all_tasks()
    return render_template('index.html', title='Lista de Tareas', tasks=tasks)

@main_bp.route('/agregar', methods=['POST'])
def agregar_tarea():
    """Process new task form and redirect to home"""
    task_text = request.form.get('task_text', '').strip()
    
    if task_text:
        if task_storage.add_task(task_text):
            flash('¡Tarea agregada correctamente!', 'success')
        else:
            flash('Error al guardar la tarea', 'error')
    else:
        flash('Por favor ingresa una tarea válida', 'error')
    
    return redirect(url_for('main.index'))


@main_bp.route('/editar/<int:task_id>')
def editar_tarea(task_id):
    """Show edit task form"""
    task = task_storage.get_task(task_id)
    if not task:
        flash('Tarea no encontrada', 'error')
        return redirect(url_for('main.index'))
    
    tasks = task_storage.get_all_tasks()
    return render_template('index.html', title='Editar Tarea', tasks=tasks, editing_task=task)

@main_bp.route('/actualizar/<int:task_id>', methods=['POST'])
def actualizar_tarea(task_id):
    """Update task"""
    task_text = request.form.get('task_text', '').strip()
    
    if task_text:
        if task_storage.update_task(task_id, text=task_text):
            flash('¡Tarea actualizada correctamente!', 'success')
        else:
            flash('Error al actualizar la tarea', 'error')
    else:
        flash('Por favor ingresa una tarea válida', 'error')
    
    return redirect(url_for('main.index'))

@main_bp.route('/delete_task/<int:task_id>')
def delete_task(task_id):
    """Delete a task"""
    if task_storage.delete_task(task_id):
        flash('Tarea eliminada', 'info')
    else:
        flash('Error al eliminar la tarea', 'error')
    return redirect(url_for('main.index'))

@main_bp.route('/completar/<int:task_id>')
def completar_tarea(task_id):
    """Mark task as completed"""
    if task_storage.update_task(task_id, completed=True):
        flash('Tarea marcada como completada', 'success')
    else:
        flash('Error al actualizar la tarea', 'error')
    return redirect(url_for('main.index'))

