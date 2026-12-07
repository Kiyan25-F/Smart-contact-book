import json
import os
import datetime
import time

data_file = "contacts.json"

def save_contacts(data):
    with open(data_file,"w") as sc:
        json.dump(data,sc)

def load_contacts():
    if os.path.exists(data_file):
        with open(data_file,"r") as lc:
            return json.load(lc)
    return []

def Checking_if_user_input_is_provided(entrance):
    while True:
        time.sleep(1.5)
        checking = entrance.strip()
        if not checking:
            print("\nplease fill this form.")
            time.sleep(1)
            entrance = input("fill this form again here: ")
        else:
            return entrance
menu = """
----------Welcome to Smart Contact Book----------
choose one of this numbers to do your work:

1.Add a new contact
2.Show all the contacts
3.Search your contact by name
4.search your contact by phone number
5.Remove a contact from your contact book
6.Exit and Save change(s)

Type your choose here: """

my_contacts = load_contacts()

while True:
    time.sleep(2)

    user_choice = input(menu)
    
    # Add a new contact
    if user_choice == "1":
        while True:
            time.sleep(1)
            stay_leave = input("\nWanna add contact(s)? (yes/no): ").lower()
            if stay_leave == "yes":
                contact_name = input("what is the name of that person? ")
                checked_name = Checking_if_user_input_is_provided(contact_name)
                contact_last_name = input("Enter your contact's last name (Optional): ")
                
                contact_phone_number = input("Enter the contact's phone number: ")
                checked_number = Checking_if_user_input_is_provided(contact_phone_number)
                while True:
                    cleaned_number = checked_number.replace("+","").replace("-","")
                    if cleaned_number.isdigit():
                        break
                    else:
                        print("please just use of natural numbers like 1,2,3,... .")
                        time.sleep(0.5)
                        checked_number = input("Type the contact's number again. ")
                while True:
                    contact_email = input("enter contact's e-mail: ")
                    checked_email = Checking_if_user_input_is_provided(contact_email)
                    if "@" not in checked_email:
                        print("\ncontact's e-mail must have @ in that.")        
                    else:
                        break
                contact_city = input("What is contact's city (optional)? ")
                
                new_contact = {
                    "contact's name" : checked_name,
                    "contact's last name" : contact_last_name,
                    "contact's number" : checked_number,
                    "contact's E-mail" : checked_email,
                    "contact's city" : contact_city,
                    "created at" : str(datetime.date.today())
                }
                my_contacts.append(new_contact)
                save_contacts(my_contacts)

            elif stay_leave == "no":
                print("Ok.backing to the main menu... .")
                time.sleep(1)
                break
            else:
                print("please just answer with yes / no.")

        
    # Show all your list (In alphabetical order)
    elif user_choice == "2":
        sorted_contacts = sorted(my_contacts, key=lambda x:x["contact's name"].lower() )
        print("----------Your Contacts----------\n")
        for contact in sorted_contacts:
            print(contact)
        time.sleep(3)

    # Search for contact(s) by name
    elif user_choice == "3":
        name_of_contact = input("enter the name of contact you want to find: ")
        checked_name_of_contact = Checking_if_user_input_is_provided(name_of_contact)
        counter = 1
        for contacts in my_contacts:
            if checked_name_of_contact.lower().strip() in contacts["contact's name"].lower().strip():
                print(f"{counter}: {contacts}")
                counter += 1


    # Search for contact(s) by phone number
    elif user_choice == "4":
        number_of_contact = input("enter the phone number: ")
        checked_number_of_contact = Checking_if_user_input_is_provided(number_of_contact)
        while True:
            cleaned = checked_number_of_contact.replace("+","").replace("-","")
            if cleaned.isdigit():
                break
            else:
                print("please just use of natural numbers like 1,2,3,... .")
                time.sleep(1)
                checked_number_of_contact = input("enter the number again here: ")
        sec_counter = 1
        for contact_number in my_contacts:
            if checked_number_of_contact in contact_number["contact's number"]:
                print(f"{sec_counter}. {contact_number}")
                sec_counter += 1

    # Remove contact(s)
    elif user_choice == "5":
        while True:
            countinue_back = input("want to remove a contact? yes/no: ").lower()
            if countinue_back == "yes":
                choosed_contact_to_remove = input("enter the name of that contact: ")
                checked_choosed_contact = Checking_if_user_input_is_provided(choosed_contact_to_remove)
                third_counter = 1
                list_for_remove = []
                for persons in my_contacts:
                    if checked_choosed_contact.lower().strip() in persons["contact's name"].lower().strip():
                        list_for_remove.append(persons)
                if not list_for_remove:
                    print("we dont have any contact with this name. ")
                    continue
                else:
                    for item in list_for_remove:
                        print(f"{third_counter}. {item}")
                        third_counter += 1
                    choosed_contact = input("enter the number of contact: ")
                    choosed_contact = Checking_if_user_input_is_provided(choosed_contact)
                    while True:
                        try:
                            int_choosed_contact = int(choosed_contact)
                            if int_choosed_contact >= 1:
                                if int_choosed_contact > len(list_for_remove):
                                    print("your number is not in list.")
                                    choosed_contact = input("enter the number again: ")
                                else:
                                    break
                            else:
                                print("your number cant be shorter than 1. ")
                                choosed_contact = input("enter the number again.: ")
                        except:
                            print("please just use of natural numbers.")
                            time.sleep(1)
                            choosed_contact = input("enter the number again.: ")
                    while True:
                        remove_leave = input("Are you sure you want to remove this contact? yes/no: ").lower()
                        if remove_leave == "yes":
                            my_contacts.remove(list_for_remove[int_choosed_contact - 1])
                            save_contacts(my_contacts)
                            break
                        elif remove_leave == "no":
                            print("you saved this contact. backing to the main menu...")
                            time.sleep(1.2)
                            break
                        else:
                            print("please just answer with yes/no ")
                            time.sleep(1)
            elif countinue_back == "no":
                print("ok.backing to the main menu...")
                time.sleep(1)
                break
            else:
                print("please just answer with yes/no.")
                time.sleep(1)
    # Exit and Save change(s)
    elif user_choice == "6":
        print("Saving changes...")
        save_contacts(my_contacts)
        time.sleep(1.5)
        print("changes saved.Bye...")
        break
    else:
        print("Unspecified input.please just choose between above numbers. ")