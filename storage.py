import json
import os
from datetime import datetime

class TaskStorage:
    def __init__(self, filename='tasks.json'):
        self.filename = filename
        self.tasks = self.load_tasks()
    
    def load_tasks(self):
        """Cargar tareas desde el archivo JSON"""
        if os.path.exists(self.filename):
            try:
                with open(self.filename, 'r', encoding='utf-8') as f:
                    return json.load(f)
            except (json.JSONDecodeError, FileNotFoundError):
                return []
        return []
    
    def save_tasks(self):
        """Guardar tareas en el archivo JSON"""
        try:
            with open(self.filename, 'w', encoding='utf-8') as f:
                json.dump(self.tasks, f, ensure_ascii=False, indent=2)
            return True
        except Exception as e:
            print(f"Error guardando tareas: {e}")
            return False
    
    def add_task(self, text):
        """Agregar nueva tarea"""
        new_task = {
            'id': self.get_next_id(),
            'text': text,
            'created_at': datetime.now().strftime('%Y-%m-%d %H:%M'),
            'completed': False
        }
        self.tasks.append(new_task)
        return self.save_tasks()
    
    def get_next_id(self):
        """Obtener el siguiente ID disponible"""
        if not self.tasks:
            return 1
        return max(task['id'] for task in self.tasks) + 1
    
    def get_task(self, task_id):
        """Obtener una tarea por ID"""
        for task in self.tasks:
            if task['id'] == task_id:
                return task
        return None
    
    def update_task(self, task_id, text=None, completed=None):
        """Actualizar una tarea"""
        for task in self.tasks:
            if task['id'] == task_id:
                if text is not None:
                    task['text'] = text
                if completed is not None:
                    task['completed'] = completed
                return self.save_tasks()
        return False
    
    def delete_task(self, task_id):
        """Eliminar una tarea"""
        self.tasks = [task for task in self.tasks if task['id'] != task_id]
        return self.save_tasks()
    
    def get_all_tasks(self):
        """Obtener todas las tareas"""
        return self.tasks
