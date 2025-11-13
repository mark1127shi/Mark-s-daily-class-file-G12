#this code is for the administration
def info():
    with open('info.txt','a') as f:
        while True:
            ID = input('Enter ID(enter stop to stop): ')
            if ID == 'stop':
                break
            title = input('Enter title: ')
            while True:
                state = input('Enter state(Borrowed & Not borrowed only): ')
                if state in ['Borrowed', 'Not borrowed']:
                    break
                print("Please type exactly 'Borrowed' or 'Not borrowed'.")
            f.write(f"ID: {ID}\nTitle: {title}\nBorrowed or not: {state}\n")
            f.write(f'\n')

def state_check():
    check = input('Enter ID or title to check: ')
    with open('info.txt','r') as f:
        #check state
        lines = f.read().split('\n\n')
        for record in lines:
            if not record.strip():
                continue        #skip empty part
            parts = record.splitlines()
            record_dict = {}
            for p in parts:
                key, value = p.split(':',1)
                record_dict[key.strip()] = value.strip()
             # check
            if (record_dict.get('ID', '').strip().lower() == check.strip().lower() or record_dict.get('Title', '').strip().lower() == check.strip().lower()):
                if record_dict.get('Borrowed or not') == 'Borrowed':
                    print('Borrowed, not available.')
                else:
                    print('Not borrowed, available now')
                return
        print('Record not found.')
#start to change the state


def state_change():
    change = input('If you want to borrow this book, enter B\nIf you want to return a book, enter R\n: ')
    ID = input('Enter ID: ').strip()
    with open('info.txt','r') as f:
        records = f.read().split('\n\n')

    update_record = []
    found = False
    for record in records:
        if not record.strip():
            continue
        parts = record.splitlines()
        record_dict = {}
        for p in parts:
            key, value = p.split(':',1)
            record_dict[key.strip()] = value.strip()
        if record_dict.get('ID', '').strip().lower() == ID.strip().lower():
            found = True
            title = record_dict.get('Title','').strip()

            if change == 'B':
               if record_dict.get('Borrowed or not') == 'Borrowed':
                   print('Sorry, not available.')
               else:
                    record_dict['Borrowed or not'] = 'Borrowed'
                    name = input('Enter name of yours: ')
                    with open('log.txt','a') as f:
                        f.write(f"{name} borrowed {record_dict['Title']}\n")
                    # write the log.
                    print('Successfully borrowed the book')

                # same to borrow
            elif change == 'R':
                if record_dict.get('Borrowed or not') == 'Not borrowed':
                    print('Sorry, the book is not borrowed yet.')
                else:
                    record_dict['Borrowed or not'] = 'Not borrowed'
                    name = input('Enter name of yours: ')
                    with open('log.txt','a') as f:
                        f.write(f"{name} returned {record_dict['Title']}\n")
                    print('Thank you for returning.')
            #rebuild the record
        new_record = f"ID: {record_dict.get('ID', '')}\nTitle: {record_dict.get('Title', '')}\nBorrowed or not: {record_dict.get('Borrowed or not', '')}"
        update_record.append(new_record)
    if not found:
        print('Book not found.')
    #to recover info.txt with the change
    with open('info.txt','w') as f:
        f.write('\n\n'.join(update_record) + '\n\n')
# to keep this info not recover, I plan to use dict to avoid the recover.

#MAIN PROCESS
while True:
    print('Press 1 for add new book')
    print('Press 2 for check the state')
    print('Press 3 for borrow/return the book')
    print('Press 4 for check the log')
    print('Press 5 for check the book if it is in the library')
    print('Press 6 to exit')
    userinput = input()
    if userinput == '1':
        info()
        print('\n')
    if userinput == '2':
        state_check()
        print('\n')
    if userinput == '3':
        state_change()
        print('\n')
    if userinput == '4':
        with open('log.txt','r') as f:
            print(f.read())
        print('\n')
    if userinput == '5':
        check_the_book_in_library = input("book's name?").strip()
        found = False
        with open('info.txt','r') as f:
            for line in f:
                if check_the_book_in_library.lower() in line.lower():
                    print(f'the book {check_the_book_in_library} is in the library')
                    found = True
                    break
        if not found:
            print('Sorry, not in the library.')
        print('\n')
    if userinput == '6':
        break





