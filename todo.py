
import json
import os

FILE_NAME = 'tasks.json'

def load_tasks():
    if os.path.exists(FILE_NAME):
        with open(FILE_NAME,'r') as file:
            return json.load(file)
    return []


def save_tasks(tasks):
    with open(FILE_NAME,'w') as file:
        json.dump(tasks,file,indent=4)

def show_tasks(tasks):
    if not tasks:
        print('No tasks found!')
        return 
    print('Your tasks are: ')
    for i,task in enumerate(tasks,1):
        print(f'{i}.{task}')
        
def add_task(tasks):
    task = input('Enter a new task: ')
    tasks.append(task)
    save_tasks(tasks)
    print('Task added')
    
def delete_task(tasks):
    show_tasks(tasks)
    try:
        task_no = int(input('Enter a task number to delete: '))
        tasks.pop(task_no -1)
        save_tasks(tasks)
        print('Task deleted!')
    except(ValueError,IndexError):
        print('Invalid task number!')
        
def main():
    tasks = load_tasks()
    while True:
        print('===To-Do-List===')
        print('1.Show tasks')
        print('2.Add task')
        print('3.Delete task')
        print('4.Exit')
        choice = input('Choose an option: ')

        if choice == '1':
            show_tasks(tasks)
        elif choice == '2':
            add_task(tasks)
        elif choice == '3':
            delete_task(tasks)
        elif choice == '4':
            print('GoodBye!')
            break
        else:
            print('Invalid choice! Try again.')

if __name__ == '__main__':
    main()
