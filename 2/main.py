from pathlib import Path

path = Path('/home/alsesd/VSCode/Python/goit-algo-hw-04/2/info.txt')

def get_cats_info(path):
    try:
        with path.open('r') as file:
            cats = file.readlines()
            cats = [cat.strip().split(',') for cat in cats]
            cats_info = [{'id': cat[0], 'name': cat[1], 'age': cat[2]} for cat in cats]
        return cats_info
    except FileNotFoundError:
        return f"Файл '{path}' не знайдено"
    except PermissionError:
        return f"Немає прав доступу до файлу '{path}'"
    except Exception as e:
        return f"Помилка при читанні файлу: {str(e)}"
    
print(get_cats_info(path))