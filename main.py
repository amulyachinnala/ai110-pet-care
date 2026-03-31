from pawpal_system import Task, Pet, Owner, Scheduler

def main():
    owner = Owner("Amulya")

    pet1 = Pet(name="Cleo", species="Cat", age=2)
    pet2 = Pet(name="Peanut", species="Dog", age=1)

    pet1.add_task(Task(name="Morning Walk", duration=30, priority="low", frequency="Daily"))
    pet1.add_task(Task(name="Dinner", duration=30, priority="high", frequency="Daily"))

    pet2.add_task(Task(name="Vet Appointment", duration=60, priority="high", frequency="Monthly"))

    owner.add_pet(pet1)
    owner.add_pet(pet2)

    app_scheduler = Scheduler(owner)
    app_scheduler.display_schedule()


if __name__ == "__main__":
    main()
