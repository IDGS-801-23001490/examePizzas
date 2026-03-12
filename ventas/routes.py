from flask import render_template, request
from sqlalchemy import func, extract
from models import db, Pedido, Cliente
from forms import BusquedaDiaForm, BusquedaMesForm
from . import ventas

DIAS_ES = {
    'Monday':    'Lunes',
    'Tuesday':   'Martes',
    'Wednesday': 'Miércoles',
    'Thursday':  'Jueves',
    'Friday':    'Viernes',
    'Saturday':  'Sábado',
    'Sunday':    'Domingo',
}

MESES_ES = {
    '1':  'Enero',   '2':  'Febrero',  '3':  'Marzo',
    '4':  'Abril',   '5':  'Mayo',      '6':  'Junio',
    '7':  'Julio',   '8':  'Agosto',    '9':  'Septiembre',
    '10': 'Octubre', '11': 'Noviembre', '12': 'Diciembre',
}


@ventas.route('/por-dia', methods=['GET', 'POST'])
def por_dia():
    form = BusquedaDiaForm(request.form)
    resultados = []
    total_dia  = 0
    dia_nombre = None

    if request.method == 'POST' and form.validate():
        dia_en = form.dia.data         
        dia_nombre = DIAS_ES.get(dia_en, dia_en)
        dia_map_mysql = {
            'Sunday':    1,
            'Monday':    2,
            'Tuesday':   3,
            'Wednesday': 4,
            'Thursday':  5,
            'Friday':    6,
            'Saturday':  7,
        }
        num = dia_map_mysql[dia_en]

        resultados = (
            db.session.query(Pedido)
            .join(Cliente)
            .filter(func.dayofweek(Pedido.fecha) == num)
            .order_by(Pedido.fecha.desc())
            .all()
        )
        total_dia = sum(float(p.total) for p in resultados)

    return render_template(
        'ventas/por_dia.html',
        form       = form,
        resultados = resultados,
        total_dia  = total_dia,
        dia_nombre = dia_nombre,
    )


@ventas.route('/por-mes', methods=['GET', 'POST'])
def por_mes():
    form = BusquedaMesForm(request.form)
    resultados = []
    total_mes  = 0
    mes_nombre = None

    if request.method == 'POST' and form.validate():
        mes_num  = int(form.mes.data)
        mes_nombre = MESES_ES.get(form.mes.data, form.mes.data)

        resultados = (
            db.session.query(Pedido)
            .join(Cliente)
            .filter(extract('month', Pedido.fecha) == mes_num)
            .order_by(Pedido.fecha.desc())
            .all()
        )
        total_mes = sum(float(p.total) for p in resultados)

    return render_template(
        'ventas/por_mes.html',
        form       = form,
        resultados = resultados,
        total_mes  = total_mes,
        mes_nombre = mes_nombre,
    )