"""
Evolution of Todo - Phase I
Console-based Todo App with CRUD Operations
"""

from dataclasses import dataclass
from typing import List, Optional
from datetime import datetime


@dataclass
class Task:
    """Represents a single todo task"""
    id: int
    title: str
    description: str
    completed: bool = False
    created_at: datetime = None
    
    def __post_init__(self):
        if self.created_at is None:
            self.created_at = datetime.now()


class TodoApp:
    """Main application class managing todo tasks"""
    
    def __init__(self):
        self.tasks: List[Task] = []
        self.next_id: int = 1
    
    def add_task(self, title: str, description: str) -> Task:
        """Create a new todo task"""
        task = Task(
            id=self.next_id,
            title=title,
            description=description
        )
        self.tasks.append(task)
        self.next_id += 1
        return task
    
    def delete_task(self, task_id: int) -> bool:
        """Remove a task by ID"""
        for i, task in enumerate(self.tasks):
            if task.id == task_id:
                self.tasks.pop(i)
                return True
        return False
    
    def update_task(self, task_id: int, title: Optional[str] = None, 
                    description: Optional[str] = None) -> Optional[Task]:
        """Modify an existing task's details"""
        task = self.get_task(task_id)
        if task:
            if title is not None:
                task.title = title
            if description is not None:
                task.description = description
            return task
        return None
    
    def mark_complete(self, task_id: int) -> Optional[Task]:
        """Toggle task completion status"""
        task = self.get_task(task_id)
        if task:
            task.completed = not task.completed
            return task
        return None
    
    def get_task(self, task_id: int) -> Optional[Task]:
        """Retrieve a task by ID"""
        for task in self.tasks:
            if task.id == task_id:
                return task
        return None
    
    def list_tasks(self) -> List[Task]:
        """Return all tasks"""
        return self.tasks


class ConsoleUI:
    """Handles console interface and user interaction"""
    
    def __init__(self):
        self.app = TodoApp()
    
    def clear_screen(self):
        """Clear console screen"""
        import os
        os.system('clear' if os.name != 'nt' else 'cls')
    
    def display_menu(self):
        """Show main menu options"""
        print("\n" + "="*50)
        print("  EVOLUTION OF TODO - Phase I")
        print("="*50)
        print("\n[1] Add Task")
        print("[2] View All Tasks")
        print("[3] Update Task")
        print("[4] Mark Task Complete/Incomplete")
        print("[5] Delete Task")
        print("[0] Exit")
        print("\n" + "-"*50)
    
    def display_tasks(self):
        """Display all tasks with status indicators"""
        tasks = self.app.list_tasks()
        
        if not tasks:
            print("\n📭 No tasks yet! Add one to get started.")
            return
        
        print("\n" + "="*50)
        print("  YOUR TASKS")
        print("="*50)
        
        for task in tasks:
            status = "✅" if task.completed else "⭕"
            print(f"\n{status} ID: {task.id}")
            print(f"   Title: {task.title}")
            print(f"   Description: {task.description}")
            print(f"   Created: {task.created_at.strftime('%Y-%m-%d %H:%M')}")
        
        print("\n" + "-"*50)
    
    def add_task_flow(self):
        """Handle task creation"""
        print("\n--- Add New Task ---")
        title = input("Title: ").strip()
        description = input("Description: ").strip()
        
        if not title:
            print("❌ Title cannot be empty!")
            return
        
        task = self.app.add_task(title, description)
        print(f"✅ Task #{task.id} created successfully!")
    
    def update_task_flow(self):
        """Handle task updates"""
        self.display_tasks()
        
        if not self.app.list_tasks():
            return
        
        try:
            task_id = int(input("\nEnter Task ID to update: "))
            task = self.app.get_task(task_id)
            
            if not task:
                print(f"❌ Task #{task_id} not found!")
                return
            
            print(f"\nCurrent Title: {task.title}")
            new_title = input("New Title (press Enter to skip): ").strip()
            
            print(f"Current Description: {task.description}")
            new_desc = input("New Description (press Enter to skip): ").strip()
            
            updated = self.app.update_task(
                task_id,
                title=new_title if new_title else None,
                description=new_desc if new_desc else None
            )
            
            if updated:
                print(f"✅ Task #{task_id} updated successfully!")
        except ValueError:
            print("❌ Invalid ID format!")
    
    def mark_complete_flow(self):
        """Handle task completion toggle"""
        self.display_tasks()
        
        if not self.app.list_tasks():
            return
        
        try:
            task_id = int(input("\nEnter Task ID to toggle: "))
            task = self.app.mark_complete(task_id)
            
            if task:
                status = "completed" if task.completed else "incomplete"
                print(f"✅ Task #{task_id} marked as {status}!")
            else:
                print(f"❌ Task #{task_id} not found!")
        except ValueError:
            print("❌ Invalid ID format!")
    
    def delete_task_flow(self):
        """Handle task deletion"""
        self.display_tasks()
        
        if not self.app.list_tasks():
            return
        
        try:
            task_id = int(input("\nEnter Task ID to delete: "))
            
            if self.app.delete_task(task_id):
                print(f"✅ Task #{task_id} deleted successfully!")
            else:
                print(f"❌ Task #{task_id} not found!")
        except ValueError:
            print("❌ Invalid ID format!")
    
    def run(self):
        """Main application loop"""
        while True:
            self.display_menu()
            choice = input("Select an option: ").strip()
            
            if choice == "1":
                self.add_task_flow()
            elif choice == "2":
                self.display_tasks()
            elif choice == "3":
                self.update_task_flow()
            elif choice == "4":
                self.mark_complete_flow()
            elif choice == "5":
                self.delete_task_flow()
            elif choice == "0":
                print("\n👋 Thanks for using Evolution of Todo!")
                break
            else:
                print("❌ Invalid option. Please try again.")
            
            input("\nPress Enter to continue...")


def main():
    """Application entry point"""
    ui = ConsoleUI()
    ui.run()


if __name__ == "__main__":
    main()