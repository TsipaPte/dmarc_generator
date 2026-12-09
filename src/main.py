import sys

import questionary

import config
import functions
import utils

def main():
    print(config.MAGENTA + "Добро пожаловать в DmarcGenerator!")
    print(config.MAGENTA + "С помощью данной утилиты Вы сможете сгенерировать DMARC-запись для Вашего домена!")
    print(config.MAGENTA + "Версия: v1.0.0")

    input("Нажмите ENTER, чтобы попасть в главное меню...")
    utils.clear_screen()

    while True:
        menu = questionary.select("Главное меню:", config.MAIN_MENU_OPTIONS, use_shortcuts=True)
        choice = menu.ask()

        if choice == "Сгенерировать DMARC":
            result = functions.generate_dmarc()
            utils.clear_screen()
            utils.rich_panel(result)
        elif choice == "Выход":
            sys.exit()

if __name__ == "__main__":
    main()
