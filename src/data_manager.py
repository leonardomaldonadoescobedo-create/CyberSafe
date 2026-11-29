def security_data_manager(weak, weak_password, weak_text, segurity_records):
    def add_security_record(weak_password, weak_text):
            try:
                if weak_password[3] == "WARNING" or weak_password[3] == "SAFE":
                     events_password = {
                        "Event_id": weak_password[0],
                        "Event": weak_password[1],
                        "Module": weak_password[2],
                        "Status": weak_password[3]
                     }

                     for key, value in events_password.items():
                             print(key, value)

                if weak_text[3] == "WARNING" or weak_text[3] == "SAFE":
                     events_text = {
                          "\nEvent_id": weak_text[0],
                          "Event": weak_text[1],
                          "Module": weak_text[2],
                          "Status": weak_text[3]
                     }

                     for key, value in events_text.items():
                            print(key, value)
            except Exception as e:
                 print(f"Error with {e}")

    def view_all_records(segurity_records):
        view_all_records = ""

        if not segurity_records:
                    print(f"- ERROR: No recors found")
                    view_all_records = "Not found"
        else:
            for i in segurity_records:
                for n in range(0, 4):
                     print(f"{i[n]}")

                if i == segurity_records[0]:
                     print()

    def search_record(segurity_records):
            try:
                search = int(input("Enter the ID you want to search for:"))

                for i in segurity_records:
                     if search == 1:
                          for i in segurity_records[0]:
                               print(i)
                          break
                     elif search == 2:
                          for i in segurity_records[1]:
                               print(i)
                          break
            except Exception as e:
                 print(f"Error with {e}")

    def update_record(segurity_records):
         update = int(input("Which field would you like to update?:"))

         list_update = []

         for i in segurity_records:
              for ipt in i:
                   if update == 1:
                        list_update.append(ipt)
                   elif update == 2:
                        list_update.append(ipt)
                   else:
                        print("That option dosen't exist")

         print(list_update[3])

         id = input("Which field would you like to change?:")

         for i in segurity_records:
              for ipt in i:
                   if id == "SAFE":
                        ipt = "WARNING"
                   elif id == "WARNING":
                        ipt = "SAFE"
                   else:
                        print("Please enter one of the statuses displayed above.")

    security_menu = [
        "1. Add Security Record",
        "2. View All Records",
        "3. Search Record",
        "4. update Record",
        "\n0. Return to Menu"
    ]

    record = {
            1: add_security_record,
            2: view_all_records,
            3: search_record,
            4: update_record,
            0:""
        }

    while True:
         for i in security_menu:
              print(i)
         try:
              segurity_option = int(input("Which option will you choose?:"))

              if segurity_option  == 1:
                   record[segurity_option](weak_password, weak_text)
              elif segurity_option in range(2, 5):
                   record[segurity_option](segurity_records)
              elif segurity_option == 0:
                  break
              else:
                   print("That option dosen't exist")
         except Exception as e:
                 print(f"Error with {e}")