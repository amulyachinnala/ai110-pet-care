from pawpal_system import Task, Pet, Owner, Scheduler

def main():
    owner = Owner("Amulya")

    pet1 = Pet(name="Cleo", breed="Poodle", age=2)
    pet2 = Pet(name="Peanut", breed="Golden Retriever", age=1)

    pet1.add_task(Task(description="Morning Walk", time="07:30", frequency="Daily"))
    pet1.add_task(Task(description="Dinner", time="18:00", frequency="Daily"))

    pet2.add_task(Task(description="Vet Appointment", time="09:00", frequency="Monthly"))

    owner.add_pet(pet1)
    owner.add_pet(pet2)

    app_scheduler = Scheduler(owner)
    app_scheduler.display_schedule()


if __name__ == "__main__":
    main()
