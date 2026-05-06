from flask import Flask, request
from flask_sqlalchemy import SQLAlchemy

app = Flask(__name__)
app.config['SQLALCHEMY_DATABASE_URI'] = 'sqlite:///search2.db'
db = SQLAlchemy(app)

class Product(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    name = db.Column(db.String(100))
    price = db.Column(db.Float)

@app.route('/search')
def search():
    q = request.args.get('q', '')

    products = Product.query.filter(
        Product.name.ilike(f"%{q}%")
    ).order_by(Product.price.desc()).all()

    return {
        "results": [p.name for p in products]
    }
