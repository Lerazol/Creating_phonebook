import re

def change_name(rows):
    name = ' '.join([rows[0],rows[1],rows[2]])
    full_names = name.split()
    if len(full_names) == 3:
        lastname = full_names[0]
        firstname = full_names[1]
        surname = full_names[2]
    elif len(full_names) == 2:
        lastname = full_names[0]
        firstname = full_names[1]
        surname = rows[2]
    elif len(full_names) == 1:
        lastname = full_names[0]
        firstname = rows[1]
        surname = rows[2]
    return lastname, firstname, surname

def change_ph(phone_string):

  phone_pattern = r"(\+7|8)\s?\(?(\d{3})\)?[-\s]?(\d{3})[-\s]?(\d{2})[-\s]?(\d{2})(\s?\(?доб.\s(\d+)\)?)?"
  replacement_pattern_1 = r"+7(\2)\3-\4-\5"
  replacement_pattern_2 = r"+7(\2)\3-\4-\5 доб.\7."
  match_obj = re.search(phone_pattern,phone_string)
  if match_obj:
    if match_obj.group(6) is None:
      cleaned_phones = re.sub(phone_pattern, replacement_pattern_1, phone_string)
    else:
      cleaned_phones = re.sub(phone_pattern, replacement_pattern_2, phone_string)
    return cleaned_phones
  else:
    return phone_string


def combining_records(new_phonebook):
    unique_dict = {}  # создаём словарь

    for record in new_phonebook[1:]:  # берём строки списка new_phonebook начиная со 2строки
        key = f"{record[0]} {record[1]}"  # ключом словаря будут Фамил и Имя,

        if key not in unique_dict:  # если ключ уникальный(не повторяется) то,
            unique_dict[key] = [field for field in record]  # значением будет вся строка с данными(ФИО, тел и .т.д.)
        else:
            existing = unique_dict[key]  # Иначе(если ключ такой уже есть) то значение по этому ключу записываем в переменню existing

            for i in range(len(record)):
                current_value = record[i].strip() if isinstance(record[i], str) else record[i]

                if not current_value:
                    continue

                existing_value = existing[i].strip() if isinstance(existing[i], str) else existing[i]

                if not existing_value:
                    existing[i] = current_value
                elif existing_value != current_value:
                    if existing[i]:
                        existing[i] = f"{existing[i]}, {current_value}"
                    else:
                        existing[i] = current_value

    # Собираем результат (добавляем заголовки обратно)
    final_list = [new_phonebook[0]] + list(unique_dict.values())
    return final_list