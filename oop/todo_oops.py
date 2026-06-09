import json
class Task:
    def __init__(self,text):
        self.text=text
        self.done=False
        
    def mark_done(self):
        self.done=True
        
    def display(self):
        box= "X" if self.done else " "
        return f"[{box}] {self.text}"
class Todolist:
    def __init__(self):
        self.tasks=[]
    def add(self,text):
        t=Task(text)
        self.tasks.append(t)
    def view_all(self):
        if self.tasks: 
            for i,v in enumerate(self.tasks):
                print(f"{i+1}.{v.display()}")
        else:
            print("No tasks in the list")
    def mark_done(self,n):
        if 1 <= n<=len(self.tasks):
            # ma=self.tasks[n-1]
            # ma.mark_done()
            self.tasks[n-1].mark_done()
        else:
            print("No task at",n)
    def delete(self,n):
        if 1 <= n<=len(self.tasks):
            removed=self.tasks.pop(n-1)
            print(f"Deleted: {removed.display()}")
        else:
            print("No task at",n)
    def save(self,filename):
        data =[{"text":t.text,"done":t.done} for t in self.tasks]
        with open(filename,"w")as f:
            json.dump(data,f)
    def load(self,filename):
        try:
            with open(filename,"r")as d:
                data=json.load(d)
        except(FileNotFoundError,json.JSONDecodeError):
            self.tasks=[]
            return 
        loaded=[]
        for i in data:
            t=Task(i["text"])
            t.done=i["done"]
            loaded.append(t)
        self.tasks=loaded
def main():
    file_name="ooptask.json"
    my_list=Todolist()
    my_list.load(file_name)
    while True:
        print("Choose the Options\n1.Task to Add\n2.Mark as Done\n3.Delete Task\n4.View Tasks\n5.Quit")
        try:
            choice=int(input("Enter Choice: "))
        except ValueError:
            print("Enter a Number")
            continue
        if choice==1:
            task=input("Enter task to add: ")
            my_list.add(task)
            my_list.save(file_name)
            # i need a variable to store the result or just calling the function is enough or can i call the function within function like save_task(add_task(tasks,task),filename)
        elif choice==2:
            my_list.view_all()
            try:
                num=int(input("Enter Task num to mark: "))
            except ValueError:
                print("Enter Number")
                continue
            my_list.mark_done(num)
            my_list.save(file_name)
        elif choice==3:
            my_list.view_all()
            try:
                num=int(input("Enter Task num to Delete: "))
            except ValueError:
                print("Enter Number")
                continue
            my_list.delete(num)
            my_list.save(file_name)
        elif choice==4:
            my_list.view_all()
        elif choice==5:
            my_list.save(file_name)
            break
        else:
            print("invalid Choice")
main()
