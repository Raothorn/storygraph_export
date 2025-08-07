import os
import datetime
import json
from storygraph_api import User, Book
from dotenv import load_dotenv


def get_book(book_id):
    book = Book()
    result = json.loads(book.book_info(book_id))
    return result


def main():
    load_dotenv()
    cookie = os.getenv('COOKIE')
    uname = os.getenv('UNAME')
    user = User()
    currently_reading = json.loads(
            user.currently_reading(uname, cookie=cookie))

    # Make currently reading book templates
    for book_result in currently_reading:
        book = get_book(book_result['book_id'])

        timestamp = str(datetime.datetime.now().timestamp())[]
        note_id = str(datetime.datetime.now().timestamp()) + book['title']
        template = (
            '---\n'
            f'id: {note_id}\n'
            'tags:\n'
            '  - book\n'
            '  - reading\n'
            '---\n'
        )
        print(template)
    print('---------')


if __name__ == "__main__":
    main()
