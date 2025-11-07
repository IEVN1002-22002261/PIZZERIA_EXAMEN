from wtforms import Form, StringField, IntegerField, RadioField, BooleanField, validators

class PedidoForm(Form):
    nombre = StringField("Nombre", [
        validators.DataRequired(message='Campo requerido')
    ])
    direccion = StringField("Dirección", [
        validators.DataRequired(message='Campo requerido')
    ])
    telefono = StringField("Teléfono", [
        validators.DataRequired(message='Campo requerido')
    ])
    cantidad = IntegerField("Num. de Pizzas", [
        validators.DataRequired(message='Campo requerido')
    ])

    tamano = RadioField("Tamaño Pizza", choices=[
        ('Chica', 'Chica $40'),
        ('Mediana', 'Mediana $80'),
        ('Grande', 'Grande $120')
    ], validators=[validators.DataRequired()])

    jamon = BooleanField("Jamón $10")
    pina = BooleanField("Piña $10")
    champinones = BooleanField("Champiñones $10")
