task = []

f = open(r"D:\Python\To-DoList\task.txt", "r")
for each_line in f:
    cleaned_line = each_line.strip()  # lines without \n
    task.append(cleaned_line)
f.close()


# Add a Task
def add_task():
    add_task = input("\nDo you want to add any task  Yes or no :\n").lower().strip()
    if add_task == "yes" or add_task == "y":
        length_of_task = int(input("How many task do you want to add : "))
        for i in range(1, length_of_task + 1):
            appendtask = input(f"Enter task {i} : ")
            task.append(appendtask)


# View Tasks
def view_task():
    view_tasks = input("\nDo you want to view task  Yes or no :\n").lower().strip()
    if view_tasks == "yes" or view_tasks == "y":
        for i in range(0, len(task)):
            print(f"Task {i+1} is : ", task[i])


# Mark Task as done
def mark_task():
    mark_task = (
        input("\nDo you want to mark any task as completed Yes or no : ")
        .lower()
        .strip()
    )
    if mark_task == "yes" or mark_task == "y":
        for i in range(0, len(task)):
            print(f"Task {i+1} is : ", task[i])

        try:
            choose_task = int(
                input("Which task number do you want to mark as completed : ")
            )
            task[choose_task - 1] = task[choose_task - 1] + " is done"
        except (ValueError, IndexError):
            print("Out of range numbers, characters and symbols are invalid ")


# Delete Task
def delete_task():
    delete_task = (
        input("\nDo you want to remove any task in this ToDoList : ").lower().strip()
    )
    if delete_task == "yes" or delete_task == "y":
        try:
            choose_task_to_delete = int(
                input("Which number task you want to remove : ")
            )
            del task[choose_task_to_delete - 1]
        except (ValueError, IndexError):
            print("Out of range numbers, characters and symbols are invalid ")


def exit_loop():
    exit_from_loop = input("\nDo you want to exit from the loop : ")
    if exit_from_loop == "yes" or exit_from_loop == "y":
        exit()


while True:
    add_task()
    view_task()
    mark_task()
    delete_task()
    exit_loop()
    f = open(r"D:\Python\To-DoList\task.txt", "w")
    for each_task in task:
        f.write(each_task + "\n")

    f.close()
