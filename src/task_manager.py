import json
import time
from datetime import datetime
# importing the 3 main modules
class Task:
    def __init__(self,taskId,title,description,priority):
        self.taskId = int(taskId)
        self.title = title
        self.description = description
        self.priority = priority
        self.status = "Pending..."
        self.now = datetime.now()
    def to_dict(self):
        return {
            "TaskId":self.taskId,
            "Title":self.title,
            "Description":self.description,
            "Priority":self.priority,
            "Status":self.status,
            "TimeStamp":self.now.strftime("%d-%b-%Y  %H-%M-%S")
        }
#Above is a task class
#Below is a decorator track_time
#if we call any function that has @decorator above it 
#it doesnot run directly it goes in control of that decorator
def track_time(func):
    def wrapper(*args,**kwargs):
        start = time.time()
        result = func(*args,**kwargs)
        end = time.time()
        print(f"{end-start} seconds...")
        return result
    return wrapper
class TaskManager:
    def __init__(self):
        self.dataStore = []
    @track_time
    def add_task(self,task_obj):
        self.dataStore.append(task_obj.to_dict())
    @track_time
    def mark_done(self,targetId):
        for d in self.dataStore:
            if d["TaskId"] == targetId:
                d["Status"] = "Completed."
                break
    @track_time
    def delete_task(self,targetId):
        self.dataStore = [i for i in self.dataStore if i["TaskId"]!=targetId]
    @track_time
    def search_task(self,stask):
        for d in self.dataStore:
            if d["TaskId"]==stask:
                print(f"Task with id {stask} found...")
                for key,values in d.items():
                    print(f"{key} : {values}")
                break
        else:
            print(f"Task with id {stask} Not found !")
    @track_time
    def save_task(self):
        if(command:=input("Enter yes to save : ").lower())=='yes':
            file_name = input("Enter file_name : ")
            with open(file_name,"w") as f:
                json.dump(self.dataStore,f,indent=4)
            print(f"Report saved in {file_name} successfully...")
#Above is a task manager class that perfoms main function
# 1. Object below
try:
    my_manager = TaskManager()

    # 2. Few Tasks created..,.
    task1 = Task(101, "Data Cleaning", "Remove nulls from CSV", "High")
    task2 = Task("102", "Visualization", "Create Bar Charts", "Medium")
except ValueError:
    print("Task Id must be an integer....")
else:
    print("--- Adding Tasks ---")
    my_manager.add_task(task1)
    my_manager.add_task(task2)

    print("\n--- Current Data in Store ---")
    for t in my_manager.dataStore:
        print(t)

    print("\n--- Updating Task 101 ---")
    my_manager.mark_done(101)

    print("\n--- After Update ---")
    for t in my_manager.dataStore:
        print(t)

    print("\n--- Deleting Task 102 ---")
    my_manager.delete_task(102)

    print("\n---Searching Task 101---")
    my_manager.search_task(101)
    print("\n--- Final List ---")
    print(my_manager.dataStore)
    my_manager.save_task()
    #Overall program uses pythons new features mostly