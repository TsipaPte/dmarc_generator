import colorama
import questionary

colorama.init(autoreset=True)

# Цвета
RED = colorama.Fore.RED
GREEN = colorama.Fore.GREEN
BLUE = colorama.Fore.BLUE
MAGENTA = colorama.Fore.MAGENTA

# Меню
MAIN_MENU_OPTIONS = ("Сгенерировать DMARC", "Выход")
POLICY_MENU_OPTIONS = (questionary.Choice("Ничего", "none"),
                       questionary.Choice("В спам", "quarantine"),
                       questionary.Choice("Отклонять", "reject"))

# Текста для вопросов
POLICY_TEXT = "Выберите, что делать, если письма НЕ прошли проверку подлинности:"

RUA_QUESTION_TEXT = "Хотите ли получать ежедневный отчёты о том, кто и с каких IP пытался отправить письма от Вашего имени?"
RUA_INPUT_TEXT = "Введите почту (формат: inbox@example.com): "

RUF_QUESTION_TEXT = "Хотите ли получать дубликаты писем, которые не прошли проверку подлинности?"
RUF_INPUT_TEXT = "Введите почту (формат: inbox@example.com): "

PCT_QUESTION_TEXT = "Хотите ли Вы настроить процент писем, к которым будут применяться данные правила (по умолчанию - 100%)?"
PCT_INPUT_TEXT = "Введите процент писем, для которых будут применяться эти правила (0-100): "

SUBDOMAIN_QUESTION_TEXT = "Хотите настроить отдельную политику для поддоменов (если нет - сохранится основная)?"
