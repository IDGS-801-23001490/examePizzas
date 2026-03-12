from flask import render_template, request, redirect, url_for, flash
from models import db, Pizza, Cliente, Pedido, DetallePedido, CarritoTemp
from forms import ClienteForm, PizzaLineaForm
from . import pedidos

PRECIOS = {'Chica': 40, 'Mediana': 80, 'Grande': 120}
INGREDIENTES_EXTRAS = {'jamon': ('Jamon', 10), 'pina': ('Pina', 10), 'champinones': ('Champinones', 10)}


@pedidos.route('/')
def index():
    todos = (
        db.session.query(Pedido)
        .join(Cliente)
        .order_by(Pedido.fecha.desc(), Pedido.id_pedido.desc())
        .all()
    )
    return render_template('pedidos/index.html', pedidos=todos)


@pedidos.route('/nuevo', methods=['GET', 'POST'])
def nuevo():
    form_cliente = ClienteForm(request.form)
    form_pizza   = PizzaLineaForm(request.form)

    carrito = CarritoTemp.query.all()

    cliente_data = {
        'nombre':    request.form.get('nombre', ''),
        'telefono':  request.form.get('telefono', ''),
        'direccion': request.form.get('direccion', ''),
        'fecha':     request.form.get('fecha', ''),
    }

    if request.method == 'POST':
        action = request.form.get('action')

        if action == 'agregar':
            tamano      = request.form.get('tamano', 'Chica')
            cantidad    = int(request.form.get('cantidad', 1))
            extras      = []
            costo_extra = 0
            for key, (nombre, precio) in INGREDIENTES_EXTRAS.items():
                if request.form.get(key):
                    extras.append(nombre)
                    costo_extra += precio * cantidad

            precio_base = PRECIOS.get(tamano, 40)
            subtotal    = precio_base * cantidad + costo_extra

            item = CarritoTemp(
                tamano       = tamano,
                ingredientes = ', '.join(extras) if extras else 'Sin extras',
                cantidad     = cantidad,
                subtotal     = subtotal,
            )
            db.session.add(item)
            db.session.commit()
            flash(f'Pizza {tamano} agregada al pedido.', 'success')
            return redirect(url_for('pedidos.nuevo'))

        if action == 'quitar':
            idx = request.form.get('idx', type=int)
            if idx is not None:
                item = CarritoTemp.query.get(idx)
                if item:
                    db.session.delete(item)
                    db.session.commit()
            return redirect(url_for('pedidos.nuevo'))

        if action == 'terminar':
            carrito = CarritoTemp.query.all()

            if not carrito:
                flash('Agrega al menos una pizza antes de terminar.', 'error')
                return redirect(url_for('pedidos.nuevo'))

            nombre    = request.form.get('nombre', '').strip()
            telefono  = request.form.get('telefono', '').strip()
            direccion = request.form.get('direccion', '').strip()
            fecha_str = request.form.get('fecha', '').strip()

            if not nombre or not telefono or not direccion or not fecha_str:
                flash('Por favor completa todos los datos del cliente.', 'error')
                return redirect(url_for('pedidos.nuevo'))

            from datetime import date
            fecha = date.fromisoformat(fecha_str)

            cliente = Cliente(
                nombre    = nombre,
                direccion = direccion,
                telefono  = telefono,
            )
            db.session.add(cliente)
            db.session.flush()

            total = sum(float(item.subtotal) for item in carrito)

            pedido = Pedido(
                id_cliente = cliente.id_cliente,
                fecha      = fecha,
                total      = total,
            )
            db.session.add(pedido)
            db.session.flush()

            for item in carrito:
                pizza = Pizza.query.filter_by(tamano=item.tamano).first()
                if not pizza:
                    pizza = Pizza(tamano=item.tamano, ingredientes=item.ingredientes, precio=PRECIOS[item.tamano])
                    db.session.add(pizza)
                    db.session.flush()

                detalle = DetallePedido(
                    id_pedido = pedido.id_pedido,
                    id_pizza  = pizza.id_pizza,
                    cantidad  = item.cantidad,
                    subtotal  = item.subtotal,
                )
                db.session.add(detalle)

            CarritoTemp.query.delete()
            db.session.commit()

            flash(f'Pedido registrado! Total a pagar: ${total:.2f}', 'success')
            return redirect(url_for('pedidos.index'))

    carrito = CarritoTemp.query.all()
    total   = sum(float(i.subtotal) for i in carrito)

    return render_template(
        'pedidos/nuevo.html',
        form_cliente = form_cliente,
        form_pizza   = form_pizza,
        carrito      = carrito,
        total        = total,
        cliente_data = cliente_data,
    )


@pedidos.route('/detalles/<int:id_pedido>')
def detalles(id_pedido):
    pedido = Pedido.query.get_or_404(id_pedido)
    return render_template('pedidos/detalles.html', pedido=pedido)


@pedidos.route('/eliminar/<int:id_pedido>', methods=['GET', 'POST'])
def eliminar(id_pedido):
    pedido = Pedido.query.get_or_404(id_pedido)
    if request.method == 'POST':
        db.session.delete(pedido)
        db.session.commit()
        flash('Pedido eliminado correctamente.', 'success')
        return redirect(url_for('pedidos.index'))
    return render_template('pedidos/eliminar.html', pedido=pedido)