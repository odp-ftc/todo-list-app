# todo.py

# Step 1: Start with an empty list to hold tasks
tasks = []

# Step 2: Add a task
def add_task(task):
    tasks.append(task)

# Step 3: View/Print tasks
def show_tasks():
    for i, task in enumerate(tasks, start=1):
        print(f"{i}. {task}")

#Step 4: Delete a task
def del_task(taskVal):
    tasks.pop(taskVal)
    print(f"Deleted: {taskVal}")

#Step 5: Mark task complete
def Mark_Complete(taskVal):
    print(f"{tasks[taskVal]} marked complete")
    tasks[taskVal] = tasks[taskVal] + str(" [Complete]")

# Step 6: Save/load tasks (extra stretch for today)


# Demo flow (you can run this file directly: python todo.py)
if __name__ == "__main__":
    add_task("Finish Cyber 201 assignment")
    add_task("Push code to GitHub")
    show_tasks()
    del_task(0)
    show_tasks()
    #view_tasks()
    #mark_complete(0)
    #view_tasks()
    #save_tasks()