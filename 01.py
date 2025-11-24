from pathlib import Path
import shutil
import sys 

def recursive_folder_copy(source, output):
    try:
        for el in source.iterdir():
            if el.is_dir():
             recursive_folder_copy(el, dir)
            else:
                ext = el.suffix[1:].lower() 
                ext_folder = output / ext
                ext_folder.mkdir(parents=True, exist_ok=True)

                try:
                    shutil.copy(el, ext_folder)
                except PermissionError:
                    print(f" Немає доступу до файлу: {el}")
                except Exception as e:
                    print(f" Помилка під час копіювання {el}: {e}")

    except FileNotFoundError:
        print(f"Директорія не знайдена: {source}")
    except PermissionError:
        print(f"Немає доступу до директорії: {source}")
    except Exception as e:
        print(f"Неочікувана помилка у {source}")

def main ():

    if len(sys.argv) < 2:
        print("Використання: main.py <source_folder> [output_folder]")
        return

    source_path = Path(sys.argv[1])
    dist_path = Path(sys.argv[2]) if len(sys.argv) >= 3 else Path("dist")

    if not source_path.exists() or not source_path.is_dir():
        print("Помилка: вихідна директорія не існує або це не папка.")
        return

    dist_path.mkdir(parents=True, exist_ok=True)
    recursive_folder_copy(source_path, dist_path)
    print(f"Файли успішно скопійовано до {dist_path}")

if __name__ == "__main__":
    main()