from flask import Flask, render_template_string

app = Flask(__name__)

books = [
    {"id": 1, "name": "Lập trình Python", "price": 85000},
    {"id": 2, "name": "Lập trình Java", "price": 95000},
    {"id": 3, "name": "Cơ sở dữ liệu", "price": 75000}
]

@app.route("/")
def home():
    html = """
    <!DOCTYPE html>
    <html lang="vi">
    <head>
        <meta charset="UTF-8">
        <title>Bookstore Python</title>
    </head>
    <body>
    <h1>Ca4</h1>
        <h1>BOOKSTORE PYTHON - CI/CD SUCCESS</h1>
        <h2>Danh sách sách</h2>
        <ul>
        {% for book in books %}
            <li>
                {{ book.name }} -
                {{ "{:,.0f}".format(book.price) }} VNĐ
            </li>
        {% endfor %}
        </ul>
    </body>
    </html>
    """
    return render_template_string(html, books=books)

@app.route("/health")
def health():
    return {"status": "ok"}

if __name__ == "__main__":
    app.run(debug=True)