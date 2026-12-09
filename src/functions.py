import sys

import questionary

import config

def generate_dmarc() -> str:
    policy = get_policy()
    sub_domain_policy = get_subdomain_policy()
    rua_mail = get_email(config.RUA_QUESTION_TEXT, config.RUA_INPUT_TEXT, "mailto:")
    ruf_mail = get_email(config.RUF_QUESTION_TEXT, config.RUF_INPUT_TEXT, "mailto:")
    pct = get_pct()

    total_data = {"p": policy, "sp": sub_domain_policy, "rua": rua_mail, "ruf": ruf_mail, "pct": pct}

    dmarc_string = "v=DMARC1; "

    for name, value in total_data.items():
        if value:
            dmarc_string += f"{name}={value}; "

    return dmarc_string[:-2]

def get_policy() -> str:
    policy_menu = questionary.select(config.POLICY_TEXT, config.POLICY_MENU_OPTIONS, use_shortcuts=True)
    policy_answer = policy_menu.ask()

    if policy_answer is None:
        sys.exit(1)

    return policy_answer

def get_email(question_text: str, email_input_text: str, return_add_text: str) -> str | None:
    include_question = questionary.confirm(question_text)
    include_answer = include_question.ask()

    if include_answer:
        email = input(email_input_text)

        return return_add_text + email

    # Если НЕ выбрано "Да" (выбрано "Нет" / нажато CTRL+C / другое)
    return

def get_pct() -> str | None:
    pct_question = questionary.confirm(config.PCT_QUESTION_TEXT)
    pct_answer = pct_question.ask()

    if pct_answer:
        while True:
            try:
                pct = int(input(config.PCT_INPUT_TEXT))
            except ValueError:
                print(config.RED + "[!] Это не число! Попробуйте ещё раз!")
            else:
                if pct >= 0 and pct <= 100:
                    return str(pct)
                else:
                    print(config.RED + "[!] Не в диапазоне от 0 до 100 (включительно)!")

    return

def get_subdomain_policy() -> str | None:
    include_subdomain_question = questionary.confirm(config.SUBDOMAIN_QUESTION_TEXT)
    include_subdomain_answer = include_subdomain_question.ask()

    if include_subdomain_answer:
        return get_policy()

    return
