from dataclasses import dataclass, field
from typing import List, Tuple

@dataclass
class Task:
    name: str
    duration: int 
    priority: str
    frequency: str = "Daily"
    is_completed: bool = False

    def mark_completed(self) -> None:
        self.is_completed = True

@dataclass
class Pet:
    name: str
    species: str
    age: int
    tasks: List[Task] = field(default_factory=list)

    def add_task(self, task: Task) -> None:
        self.tasks.append(task)

    def get_pending_tasks(self) -> List[Task]:
        return [task for task in self.tasks if not task.is_completed]

@dataclass
class Owner:
    name: str
    pets: List[Pet] = field(default_factory=list)

    def add_pet(self, pet: Pet) -> None:
        self.pets.append(pet)

    def get_all_tasks(self) -> List[Tuple[str, Task]]:
        all_tasks = []
        for pet in self.pets:
            for task in pet.tasks:
                all_tasks.append((pet.name, task))
        return all_tasks

class Scheduler:
    def __init__(self, owner: Owner):
        self.owner = owner

    def generate_daily_schedule(self) -> dict:
        schedule = {}
        all_tasks = self.owner.get_all_tasks()
        
        for pet_name, task in all_tasks:
            if not task.is_completed:
                if task.time not in schedule:
                    schedule[task.time] = []
                
                schedule[task.time].append(f"{pet_name}: {task.description}")
        
        return dict(sorted(schedule.items()))

    def display_schedule(self) -> None:
        schedule = self.generate_daily_schedule()
        
        print(f"\n--- Daily Schedule for {self.owner.name}'s Pets ---")
        if not schedule:
            print("All clear! No pending tasks for today.")
            return
            
        for time, tasks in schedule.items():
            print(f"[{time}]")
            for task_desc in tasks:
                print(f"  - {task_desc}")