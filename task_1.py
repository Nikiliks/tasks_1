# task 1
date = input("Введите дату: ")
task = input("Введите задачу: ")
print(date, task)

# task 2
for i in range(3):
    date = input("Введите дату: ")
    task = input("Введите задачу: ")
    print(date, task)

# task 3
task_dict = {}
for i in range(3):
    date = input('Введите дату: ')
    task = input('Введите задачу: ')
    task_dict[date] = task
    print(task_dict)