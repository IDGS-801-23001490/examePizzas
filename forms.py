from wtforms import Form, StringField, IntegerField, SelectField, DateField, validators

class ClienteForm(Form):
    nombre    = StringField("Nombre completo", [
        validators.DataRequired(message="El nombre es requerido"),
        validators.Length(min=2, max=100, message="Entre 2 y 100 caracteres")
    ])
    direccion = StringField("Dirección", [
        validators.DataRequired(message="La dirección es requerida"),
        validators.Length(max=200)
    ])
    telefono  = StringField("Teléfono", [
        validators.DataRequired(message="El teléfono es requerido"),
        validators.Length(max=20)
    ])
    fecha     = DateField("Fecha del pedido", [
        validators.DataRequired(message="La fecha es requerida")
    ], format='%Y-%m-%d')


class PizzaLineaForm(Form):
    tamano    = SelectField("Tamaño", choices=[
        ('Chica',   'Chica – $40'),
        ('Mediana', 'Mediana – $80'),
        ('Grande',  'Grande – $120'),
    ])
    jamon        = StringField("Jamón $10")
    pina         = StringField("Piña $10")
    champinones  = StringField("Champiñones $10")
    cantidad     = IntegerField("Num. de pizzas", [
        validators.NumberRange(min=1, message="Mínimo 1 pizza")
    ], default=1)


class BusquedaDiaForm(Form):
    dia = SelectField("Día de la semana", choices=[
        ('Monday',    'Lunes'),
        ('Tuesday',   'Martes'),
        ('Wednesday', 'Miércoles'),
        ('Thursday',  'Jueves'),
        ('Friday',    'Viernes'),
        ('Saturday',  'Sábado'),
        ('Sunday',    'Domingo'),
    ], validators=[validators.DataRequired()])


class BusquedaMesForm(Form):
    mes = SelectField("Mes", choices=[
        ('1',  'Enero'),   ('2',  'Febrero'),  ('3',  'Marzo'),
        ('4',  'Abril'),   ('5',  'Mayo'),      ('6',  'Junio'),
        ('7',  'Julio'),   ('8',  'Agosto'),    ('9',  'Septiembre'),
        ('10', 'Octubre'), ('11', 'Noviembre'), ('12', 'Diciembre'),
    ], validators=[validators.DataRequired()])