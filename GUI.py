from tkinter import *
from tkinter import ttk
from logic import *

# Initialize window

window = Tk()
window.title('Книги')
window.geometry('600x440')
window.resizable(False, False)

# funcs for buttons and tables

def catalogue_selected(event):
    # Parsing
    catalogue_orig = catalogues_table.get()
    catalogue = catalogue_orig.split()
    if len(catalogue) > 1:
        new_catalogue = ''
        for i in range(len(catalogue)-1):
            new_catalogue += catalogue[i] + '-'
        new_catalogue += catalogue[i+1]
    else:
        new_catalogue = catalogue[0]

    for i in range(len(catalogues)):
        if catalogues[i] == catalogue_orig:
            number = i + 2
    formated_catalogue = f'{new_catalogue.lower()}_{number}'
    books = get_catalogue(formated_catalogue)
    
    # Showing result
    amount = ttk.Label(text=f'Количество книг в каталоге: {len(books)}', anchor='center')
    amount.place(x=75, y=85, width=200, height=30)
    five_star_amount = ttk.Label(text=f'Количество книг с оценкой 5: {len(get_five_star(books))}', anchor='center')
    five_star_amount.place(x=325, y=85, width=200, height=30)
    average_price = ttk.Label(text=f'Средняя цена книги: {get_average_price(books)}', anchor='center')
    average_price.place(x=75, y=145, width=200, height=30)
    average_raiting = ttk.Label(text=f'Средняя оценка книги: {get_average_rating(books)}', anchor='center')
    average_raiting.place(x=325, y=145, width=200, height=30)

    bestbook = get_best_book(books)
    bestbook_text = ttk.Label(text='Лучшая книга', anchor='center')
    bestbook_text.place(x=250, y=205, width=100, height=30)
    bestbook_price = ttk.Label(text=f'Цена: {bestbook['price']}', anchor='center')
    bestbook_price.place(x=175, y=325, width=100, height=30)
    bestbook_rating = ttk.Label(text=f'Рейтинг: {bestbook['rating']}', anchor='center')
    bestbook_rating.place(x=325, y=325, width=100, height=30)
    bestbook_name = ttk.Label(text=bestbook['name'], anchor='center')
    bestbook_name.place(x=50, y=265, width=500, height=30)
        

# Vidgets

toptext = ttk.Label(text='Каталог:', font=['Times New roman', 14], anchor='center')
toptext.place(x=175, y=25, width=75, height=30)
catalogues = [
'Travel', 'Mystery', 'Historical Fiction', 'Sequential Art', 'Classics', 'Philosophy',
'Romance', 'Womens Fiction', 'Fiction', 'Childrens', 'Religion', 'Nonfiction', 'Music',
'Default', 'Science Fiction', 'Sports and Games', 'Add a comment', 'Fantasy', 'New Adult',
'Young Adult', 'Science', 'Poetry', 'Paranormal', 'Art', 'Psychology', 'Autobiography',
'Parenting', 'Adult Fiction', 'Humor', 'Horror', 'History', 'Food and Drink', 'Christian Fiction',
'Business', 'Biography', 'Thriller', 'Contemporary', 'Spirituality', 'Academic', 'Self Help', 'Historical', 
'Christian', 'Suspense', 'Short Stories', 'Novels', 'Health', 'Politics', 'Cultural', 'Erotica', 'Crime'
]
catalogues_table = ttk.Combobox(values=catalogues, state='readonly')
catalogues_table.bind("<<ComboboxSelected>>", catalogue_selected)
catalogues_table.place(x=275, y=25, width=150, height=30)



window.mainloop()