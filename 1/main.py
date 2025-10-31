



def total_salary(file):
    try:
        with open(file, 'r') as file:
            salaries = file.readlines()
            salaries = [(salary.strip()) for salary in salaries]
            salaries = [salary.split(',') for salary in salaries]
            salaries = [float(salary[1]) for salary in salaries]
            total_salary = round(sum(salaries), 2)
            middle_salary = round(total_salary / len(salaries), 2)
            salaries = (total_salary, middle_salary)
        return salaries
    except FileNotFoundError:
        return f"Файл '{file}' не знайдено"
    except PermissionError:
        return f"Немає прав доступу до файлу '{file}'"
    except Exception as e:
        return f"Помилка при читанні файлу: {str(e)}"

print(total_salary('/home/alsesd/VSCode/Python/goit-algo-hw-04/1/salary.txt'))
