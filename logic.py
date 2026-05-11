from bs4 import *
import requests

# Parsing

def get_book_data(li_tag):
    book_data = {}
    book_data['name'] = _get_name(li_tag)
    book_data['rating'] = _get_star_rating(li_tag)
    book_data['price'] = _get_price(li_tag)
    return book_data

def _get_star_rating(li_tag):
    rating = li_tag.p['class'][1]
    if rating == 'One':
        rating = 1
    elif rating == 'Two':
        rating = 2
    elif rating == 'Three':
        rating = 3
    elif rating == 'Four':
        rating = 4
    else:
        rating = 5
    return rating

def _get_name(li_tag):
    name = li_tag.h3.a['title']
    return name

def _get_price(li_tag):
    price = li_tag.find_all('div')[1].p.string
    price = float(price.split('Â£')[1])
    return price

def _get_image(li_tag):
    url = li_tag.div.a.img.get('src')
    return url

def get_catalogue(catalogue_name):
    req = requests.get(f'https://books.toscrape.com/catalogue/category/books/{catalogue_name}')
    html = req.text
    soup = BeautifulSoup(html, features='html.parser')
    li_tag_list = soup.body.find_all('div')[14].ol.find_all('li') # each 'li' tag corresponds a book  
    #return li_tag_list 

    books = []
    for li_tag in li_tag_list:
        book = get_book_data(li_tag)
        books.append(book)
    return books

# Logic

def get_average_rating(books):
    summ = 0
    for book in books:
        summ += book['rating']
    avg = summ / len(books)
    return round(avg, 2)

def get_average_price(books):
    summ = 0
    for book in books:
        summ += book['price']
    avg = summ / len(books)
    return round(avg, 2)

def get_five_star(books):
    names = []
    for book in books:
        if book['rating'] == 5:
            names.append(book['name'])
    return names

def get_best_book(books):
    rating = 1000
    index = None
    for i in range(len(books)):
        cur_rating = books[i]['price'] - (books[i]['rating'] * 10)
        if cur_rating <= rating:
            rating = cur_rating
            index = i
    return books[index]