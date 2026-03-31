import unittest
from pawpal_system import Task, Pet

class TestPawPalSystem(unittest.TestCase):

    def test_task_completion(self):
        """Verify that calling mark_completed() changes the task's status to True."""
        # 1. Setup: Create a new task
        test_task = Task(description="Give Medicine", time="08:00 AM", frequency="Daily")
        
        # 2. Check initial state (should be False)
        self.assertFalse(test_task.is_completed, "New tasks should not be completed by default.")
        
        # 3. Action: Call the method
        test_task.mark_completed()
        
        # 4. Verify: Check the new state (should be True)
        self.assertTrue(test_task.is_completed, "Task was not marked as completed after calling the method.")

    def test_task_addition(self):
        """Verify that adding a task to a Pet increases that pet's task count."""
        # 1. Setup: Create a pet and a task
        test_pet = Pet(name="Buddy", breed="Golden Retriever", age=4)
        test_task = Task(description="Morning Walk", time="07:30 AM", frequency="Daily")
        
        # 2. Check initial state (should be 0)
        self.assertEqual(len(test_pet.tasks), 0, "A new pet should have 0 tasks.")
        
        # 3. Action: Add the task to the pet
        test_pet.add_task(test_task)
        
        # 4. Verify: Check the new count and ensure the task is in the list
        self.assertEqual(len(test_pet.tasks), 1, "The pet's task count should be 1 after adding a task.")
        self.assertIn(test_task, test_pet.tasks, "The specific task was not found in the pet's task list.")

if __name__ == '__main__':
    unittest.main()