import json
def add_task(tasks,text):
    if text!="":
        dic={"text":text,"done":False}
        tasks.append(dic)
    else:
        print("Enter Task ")
    return tasks
def view_tasks(tasks):
    if tasks:
        for i,k in enumerate(tasks):
            if k["done"]:
                print(f"{i+1}.[X] {k['text']}")
            else:
                print(f"{i+1}.[ ] {k['text']}")
    else:
        print("No iteams on Task list")
def mark_done(tasks,n):
    if 1<=n<=len(tasks):
        t=tasks[n-1]
        if t["done"]:
            print("Taks Already Marked as done")
            return view_tasks(tasks)
        else:
            t["done"]=True
            print("Marked Sucessfully")
    else:
        print("No Task On",n)
    return view_tasks(tasks)
def delete_task(tasks,n):
    if 1<=n<=len(tasks):
        remo=tasks.pop(n-1)
        print(f"Deleted {remo['text']}")
    else:
        print("No Task On",n)
    return tasks
        
def save_task(tasks,filename):
    with open(filename,"w") as f:
            json.dump(tasks,f)
def load_tasks(filename):
    try:
        with open(filename,"r") as f:
            content=f.read().strip()
            if content:
                return json.loads(content)
            else:
                return []
    except (FileNotFoundError,json.JSONDecodeError):
        return []
        
def main():
    file_name="task.json"
    # with open(file_name) as f:
    #     print(repr(f.read())) 
    tasks=load_tasks(file_name)
    while True:
        print("Choose the Options\n1.Task to Add\n2.Mark as Done\n3.Delete Task\n4.View Tasks\n5.Quit")
        try:
            choice=int(input("Enter Choice: "))
        except ValueError:
            print("Enter a Number")
            continue
        if choice==1:
            task=input("Enter task to add: ")
            new_task=add_task(tasks,task)
            save_task(new_task,file_name)
            # i need a variable to store the result or just calling the function is enough or can i call the function within function like save_task(add_task(tasks,task),filename)
        elif choice==2:
            view_tasks(tasks)
            num=int(input("Enter Task num to mark: "))
            task_done=mark_done(tasks,num)
            save_task(task_done,file_name)
        elif choice==3:
            view_tasks(tasks)
            num=int(input("Enter Task num to Delete: "))
            to_del=delete_task(tasks,num)
            save_task(to_del,file_name)
        elif choice==4:
            view_tasks(tasks)
        elif choice==5:
            save_task(tasks,file_name)
            break
        else:
            print("invaild Choice")
    return save_task(tasks,file_name)
main()
