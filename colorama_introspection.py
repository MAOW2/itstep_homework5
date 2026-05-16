import colorama
from colorama import Fore, Back, Style, init, just_fix_windows_console
init(autoreset=True)
def get_object_type(obj):
    if callable(obj):
        return "функція / метод"
    if isinstance(obj, str):
        return "атрибут для оформлення тексту"
    return "об'єкт бібліотеки"
def show_info(name, obj, description):
    print(Fore.CYAN + "\nНазва:", name)
    print("Тип:", get_object_type(obj))
    print("Можна викликати як функцію:", "так" if callable(obj) else "ні")
    print("Опис:", description)
print(Fore.GREEN + "Інтроспекція бібліотеки colorama")
print("\nВерсія бібліотеки:", getattr(colorama, "__version__", "невідома"))
public_items = []
for item in dir(colorama):
    if not item.startswith("_"):
        public_items.append(item)
print("Кількість відкритих атрибутів і методів:", len(public_items))
print("\nНайважливіші елементи бібліотеки:")
important_items = ["Fore", "Back", "Style", "init", "just_fix_windows_console"]
for item in important_items:
    print("-", item)
show_info("Fore.RED", Fore.RED, "змінює колір тексту на червоний")
show_info("Fore.GREEN", Fore.GREEN, "змінює колір тексту на зелений")
show_info("Back.YELLOW", Back.YELLOW, "змінює колір фону на жовтий")
show_info("Style.BRIGHT", Style.BRIGHT, "робить текст яскравішим")
show_info("Style.RESET_ALL", Style.RESET_ALL, "скидає колір і стиль тексту")
show_info("init", init, "налаштовує colorama для роботи в консолі")
show_info(
    "just_fix_windows_console",
    just_fix_windows_console,
    "допомагає правильно показувати кольори у Windows"
)
print("\nПриклади роботи colorama:")
print(Fore.RED + "Цей текст червоний")
print(Fore.GREEN + "Цей текст зелений")
print(Back.YELLOW + "Цей текст має жовтий фон")
print(Style.BRIGHT + "Цей текст яскравий")
print(Style.RESET_ALL + "Тут стиль повернувся до звичайного")
print("\nВисновок:")
print("Colorama потрібна для оформлення тексту в консолі.")
print("За її допомогою можна змінювати колір тексту, фон і стиль написання.")