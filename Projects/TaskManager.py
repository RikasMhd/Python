import os 
FILE_NAME="tasks.txt"

#load tasks from file
def load_tasks():
    tasks={}
    if os.path.exists(FILE_NAME):
        with open(FILE_NAME,"r") as file:
            for line in file:
                task_id,title,status=line.strip().split(" | ")
                tasks[int(task_id)]={"title:",title,"ststus:",status}
    return tasks

#save tasks to file
def save_tasks(tasks):
    with open(FILE_NAME,"w")as file:
        for task_id,task in tasks.items():
            file.write(f"{task_id} | {task['title']} | {task['status']}\n")

#Add a new task
def add_task(tasks):
    title=input("Enter Task Title: ")
    task_id=max(tasks.keys(),default=0)+1
    tasks[task_id]={"title":title,"status":"incomplete"}
    print(f"Task {title} added.")

#View all task
def view_tasks(tasks):
    if not tasks:
        print("No Tasks Available")
    else:
        for task_id,task in tasks.items():
            print(f"[{task_id}] {task['title']}-{task['status']}")

#Mark task as complete
def mark_task_complete(task):
    task_id=int(input("Enter task id to mark as completed:"))
    if task_id in tasks:
        tasks[task_id]["ta"]