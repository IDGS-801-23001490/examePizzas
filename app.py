from flask import Flask, render_template
from flask_wtf.csrf import CSRFProtect
from config import DevelopmentConfig
from models import db
from pedidos.routes import pedidos
from ventas.routes import ventas

app = Flask(__name__)
app.config.from_object(DevelopmentConfig)

app.register_blueprint(pedidos, url_prefix='/pedidos')
app.register_blueprint(ventas, url_prefix='/ventas')

db.init_app(app)
csrf = CSRFProtect(app)

@app.errorhandler(404)
def page_not_found(e):
    return render_template('404.html'), 404

@app.route("/")
def index():
    return render_template("home.html")

if __name__ == '__main__':
    with app.app_context():
        db.create_all()
        from models import Pizza
        if Pizza.query.count() == 0:
            pizzas = [
                Pizza(tamano='Chica',   ingredientes='Queso, Jitomate',       precio=40.00),
                Pizza(tamano='Mediana', ingredientes='Queso, Jitomate',       precio=80.00),
                Pizza(tamano='Grande',  ingredientes='Queso, Jitomate',       precio=120.00),
            ]
            db.session.add_all(pizzas)
            db.session.commit()
    app.run(debug=True)