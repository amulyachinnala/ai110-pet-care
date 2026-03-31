# PawPal+ Project Reflection

## 1. System Design

**a. Initial design**

- Briefly describe your initial UML design.
- What classes did you include, and what responsibilities did you assign to each?

Person class
    -attributes: name, email, address
    -methods: getName, getEmail, getAddress
Owner class (Owner "is a" Person)
    -attributes: numPets, pets[], preferences, availability
    -methods: getPets, getPreferences, getAvailability
Pet class (Owner "has a" Pet)
    -attributes: name, breed, age, size
    -methods: getName, getBreed, getAge, getSize
Task class
    -attributes: taskName, duration, priority
    -methods: editDuration, editPriority
DailyPlan class (DailyPlan "has a" task)
    -attributes: scheduledTasks[]
    methods: generateSchedule(owner, tasks)

**b. Design changes**

- Did your design change during implementation?
- If yes, describe at least one change and why you made it.

Yes, I made it so that a pet had tasks that could be assigned to it (i.e. grooming) and added a method to return the pending tasks. For the owner, I added the functionality to add pets and get all the tasks currently assigned to each pet. I also made a scheduler class that could generate and display the daily schedule.

## 2. Scheduling Logic and Tradeoffs

**a. Constraints and priorities**

- What constraints does your scheduler consider (for example: time, priority, preferences)?
- How did you decide which constraints mattered most?

**b. Tradeoffs**

- Describe one tradeoff your scheduler makes.
- Why is that tradeoff reasonable for this scenario?

---

## 3. AI Collaboration

**a. How you used AI**

- How did you use AI tools during this project (for example: design brainstorming, debugging, refactoring)?
- What kinds of prompts or questions were most helpful?

**b. Judgment and verification**

- Describe one moment where you did not accept an AI suggestion as-is.
- How did you evaluate or verify what the AI suggested?

---

## 4. Testing and Verification

**a. What you tested**

- What behaviors did you test?
- Why were these tests important?

**b. Confidence**

- How confident are you that your scheduler works correctly?
- What edge cases would you test next if you had more time?

---

## 5. Reflection

**a. What went well**

- What part of this project are you most satisfied with?

**b. What you would improve**

- If you had another iteration, what would you improve or redesign?

**c. Key takeaway**

- What is one important thing you learned about designing systems or working with AI on this project?
