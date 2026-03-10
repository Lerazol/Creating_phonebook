import csv
from modul_functions import change_name, change_ph,combining_records

with open("phonebook_raw.csv", encoding="utf-8") as f:
  rows = csv.reader(f, delimiter=",")
  contacts_list = list(rows)

new_phonebook = []
for rows in contacts_list:
  lastname, firstname, surname = change_name(rows)
  organization = rows[3]
  position = rows[4]
  phone = rows[5]
  new_phone= change_ph(phone)
  email = rows[6]

  new_line = [lastname, firstname, surname, organization, new_phone, email]
  new_phonebook.append(new_line)

final_phonebook = combining_records(new_phonebook)

with open("new_phonebook.csv", "w", encoding="utf-8") as f:
  datawriter = csv.writer(f, delimiter=',')
  datawriter.writerows(final_phonebook )




