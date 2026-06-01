#print("APP.PY IS RUNNING")
from werkzeug.security import generate_password_hash, check_password_hash
import sqlite3
from database import create_tables
#from seed_books import books
create_tables()
from flask import Flask, render_template, request, redirect, session
app = Flask(__name__, template_folder='templates')
app.secret_key = "supersecretkey"
@app.context_processor
def inject_user():
    return {
        "current_user": {
            "username": session.get("username"),
            "role": session.get("role")
        }
    }

# Library class (like C++ class)
class Library:
    def __init__(self): #constructor
        pass
        #self.books = []   # like vector<string>
        #self.users = []
        #self.id_counter = 1
        ##self.current_user = None

    # def add_book(self, title, author, genre):
    #     book = {
    #         "id": self.id_counter,
    #         "title": title,
    #         "author": author,
    #         "genre": genre,
    #         "available": True
    #     }
    #     self.books.append(book)
    #     self.id_counter += 1

    def add_book(self, title, author, genre):
        conn = sqlite3.connect("library.db")
        cur = conn.cursor()

        cur.execute(
            "INSERT INTO books (title, author, genre, available, borrowed_by) VALUES (?, ?, ?, ?, ?)",
            (title, author, genre, 1, None)
        )

        conn.commit()
        conn.close()
    


    # def get_books(self):
    #     return self.books

    def get_books(self):
        conn = sqlite3.connect("library.db")
        cur = conn.cursor()

        cur.execute("SELECT * FROM books")
        rows = cur.fetchall()

        books = []
        for row in rows:
            books.append({
                "id": row[0],
                "title": row[1],
                "author": row[2],
                "genre": row[3],
                "available": bool(row[4]),
                "borrowed_by": row[5]
            })

        conn.close()
        return books
    
    
    #---------------USERS-----------#


    # def register_user(self, username, password, role):
    #     user = {
    #         "id": len(self.users) + 1,
    #         "username": username,
    #         "password": password,
    #         "role": role
    #     }
    #     self.users.append(user)

    def register_user(self, username, password, role):
        conn = sqlite3.connect("library.db")
        cur = conn.cursor()

        hashed_password = generate_password_hash(password)

        cur.execute(
            "INSERT INTO users (username, password, role) VALUES (?, ?, ?)",
            (username, hashed_password, role)
        )
        print("HASHED:", hashed_password)
        conn.commit()
        conn.close()

    # def login_user(self, username, password):
    #     for user in self.users:
    #         if user["username"] == username and user["password"] == password:
    #             self.current_user = user
    #             return True
    #     return False
    
    def login_user(self, username, password):
        conn = sqlite3.connect("library.db")
        cur = conn.cursor()

        cur.execute(
            "SELECT * FROM users WHERE username = ?",
            (username,)
        )
        

        user = cur.fetchone()
        print("USER FROM DB:", user)
        conn.close()

        if user and check_password_hash(user[2], password):
            session['username'] = user[1]
            session['role'] = user[3]
            return True

        return False
    

    # def borrow_book(self, book_id):
    #     for book in self.books:
    #         if book["id"] == book_id and book["available"]:
    #             book["available"] = False
    #             book["borrowed_by"] = self.current_user["username"]
    #             return True
    #     return False

    def borrow_book(self, book_id):
        conn = sqlite3.connect("library.db")
        cur = conn.cursor()

        username = session.get('username')

        cur.execute("SELECT title FROM books WHERE id = ?", (book_id,))
        book = cur.fetchone()

        if book:
            cur.execute(
                "UPDATE books SET available = 0, borrowed_by = ? WHERE id = ? AND available = 1",
                (username, book_id)
            )

            cur.execute(
                "INSERT INTO history (username, book_id, book_title, action) VALUES (?, ?, ?, ?)",
                (username, book_id, book[0], "borrow")
            )

        conn.commit()
        conn.close()


    def search_books(self, keyword):
        conn = sqlite3.connect("library.db")
        cur = conn.cursor()

        query = """
        SELECT * FROM books 
        WHERE title LIKE ? OR author LIKE ? OR genre LIKE ?
        """

        like_keyword = f"%{keyword}%"

        cur.execute(query, (like_keyword, like_keyword, like_keyword))
        rows = cur.fetchall()

        books = []
        for row in rows:
            books.append({
                "id": row[0],
                "title": row[1],
                "author": row[2],
                "genre": row[3],
                "available": bool(row[4]),
                "borrowed_by": row[5]
            })

        conn.close()
        return books
    
    # def return_book(self, book_id):
    #     for book in self.books:
    #         if book["id"] == book_id and not book["available"]:
    #             book["available"] = True
    #             book["borrowed_by"] = None
    #             return True
    #     return False

    def return_book(self, book_id):
        conn = sqlite3.connect("library.db")
        cur = conn.cursor()

        username = session.get('username')

        cur.execute("SELECT title FROM books WHERE id = ?", (book_id,))
        book = cur.fetchone()

        if book:
            cur.execute(
                "UPDATE books SET available = 1, borrowed_by = NULL WHERE id = ?",
                (book_id,)
            )

            cur.execute(
                "INSERT INTO history (username, book_id, book_title, action) VALUES (?, ?, ?, ?)",
                (username, book_id, book[0], "return")
            )

        conn.commit()
        conn.close()
    
    # def remove_book(self, book_id):
    #     for book in self.books:
    #         if book["id"] == book_id:
    #             self.books.remove(book)
    #             return True
    #     return False

    def remove_book(self, book_id):
        conn = sqlite3.connect("library.db")
        cur = conn.cursor()

        cur.execute("DELETE FROM books WHERE id = ?", (book_id,))

        conn.commit()
        conn.close()

    def get_all_history(self):
        conn = sqlite3.connect("library.db")
        cur = conn.cursor()

        cur.execute("SELECT * FROM history ORDER BY timestamp DESC")
        rows = cur.fetchall()

        history = []
        for row in rows:
            history.append({
                "username": row[1],
                "book_title": row[3],
                "action": row[4],
                "time": row[5]
            })

        conn.close()
        return history
    
    def get_user_history(self, username):

        conn = sqlite3.connect("library.db")
        cur = conn.cursor()

        cur.execute(
            """
            SELECT * FROM history
            WHERE username = ?
            ORDER BY timestamp DESC
            """,
            (username,)
        )

        rows = cur.fetchall()

        history = []

        for row in rows:
            history.append({
                "username": row[1],
                "book_title": row[3],
                "action": row[4],
                "time": row[5]
            })

        conn.close()

        return history

# Create object (like Library lib;)
lib = Library()  



@app.route('/')
def home():
    return render_template(
        'home.html'
        # current_user={
        #     "username":session.get('username'),
        #     "role":session.get('role')
        # }
    )

@app.route('/add', methods=['GET', 'POST'])
def add_book():
    if 'username' not in session:
        return redirect('/login')
    if session.get('role') != "admin" :
        return "Access Denied"
    if request.method == 'POST':
        title = request.form['title']
        author = request.form['author']
        genre = request.form['genre']

        lib.add_book(title, author, genre)
        return redirect('/books')

    return render_template('add_book.html' 
        # current_user={
        #     "username":session.get('username'),
        #     "role":session.get('role')
        # }
    )

@app.route('/remove', methods=['POST'])
def remove():
    if 'username' not in session:
        return redirect('/login')

    if session.get('role') != "admin":
        return "Access Denied"

    book_id = int(request.form['book_id'])
    lib.remove_book(book_id)

    return redirect('/books')

# @app.route('/books')
# def view_books():
#     books = lib.get_books()
#     return render_template(
#         'view_books.html', 
#         books=books
#         # current_user={
#         #     "username":session.get('username'),
#         #     "role":session.get('role')
#         # }
#     )

@app.route("/books")
def view_books():

    sort = request.args.get("sort")

    sorted_books = lib.get_books()

    if sort == "title_asc":
        sorted_books.sort(
            key=lambda x: x["title"].lower()
        )

    elif sort == "title_desc":
        sorted_books.sort(
            key=lambda x: x["title"].lower(),
            reverse=True
        )

    elif sort == "newest":
        sorted_books.sort(
            key=lambda x: x["id"],
            reverse=True
        )

    elif sort == "oldest":
        sorted_books.sort(
            key=lambda x: x["id"]
        )

    return render_template(
        "view_books.html",
        books=sorted_books
    )

@app.route('/register', methods=['GET', 'POST'])
def register():
    if request.method == 'POST':
        username = request.form['username']
        password = request.form['password']
        role = request.form['role']

        lib.register_user(username, password, role)
        return redirect('/login')

    return render_template(
        'register.html'
        # current_user={
        #     "username":session.get('username'),
        #     "role":session.get('role')
        # }
    )
    

@app.route('/login', methods=['GET', 'POST'])
def login():
    error=None
    if request.method == 'POST':
        username = request.form['username']
        password = request.form['password']

        if lib.login_user(username, password):
            return redirect('/')
        
        error= "Invalid credentials or password"

    return render_template(
        'login.html',
        error=error
        # current_user={
        #     "username":session.get('username'),
        #     "role":session.get('role')
        # }
    )   

@app.route('/borrow', methods=['POST'])
def borrow():
    if 'username' not in session:
        return redirect('/login')

    book_id = int(request.form['book_id'])
    lib.borrow_book(book_id)

    return redirect('/books')

@app.route('/return', methods=['POST'])
def return_book():
    if 'username' not in session:
        return redirect('/login')

    book_id = int(request.form['book_id'])
    lib.return_book(book_id)

    return redirect('/books')


@app.route('/search', methods=['GET'])
def search():
    keyword = request.args.get('keyword')

    if keyword:
        books = lib.search_books(keyword)
    else:
        books = lib.get_books()

    return render_template(
        'view_books.html',
        books=books
        # current_user={
        #     "username":session.get('username'),
        #     "role":session.get('role')
        # }
    )

@app.route('/history')
def history():
    if 'username' not in session:
        return redirect('/login')

    if session.get('role')=='admin':
        data = lib.get_all_history()
    else:
        data=lib.get_user_history(session.get('username'))
    
    return render_template(
        'history.html',
        history=data
        # current_user={
        #     "username":session.get('username'),
        #     "role":session.get('role')
        # }
    )

@app.route('/logout')
def logout():
    session.clear()
    return redirect('/login')

if __name__ == '__main__':
    app.run(debug=True)
