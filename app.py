from flask import Flask, render_template, request, make_response, jsonify, json
from datetime import datetime
import forms

app = Flask(__name__)

@app.route('/', methods=['GET', 'POST'])
def pedidos():
    form = forms.PedidoForm(request.form)

    detalle = []
    ventas = []
    mensaje = ""
    total_dia = 0

    # --- Leer cookies ---
    data_str = request.cookies.get("detalle_pizzas")
    if data_str:
        detalle = json.loads(data_str)

    ventas_str = request.cookies.get("cookie_ventas")
    if ventas_str:
        ventas = json.loads(ventas_str)
        total_dia = sum(v['total'] for v in ventas)

    # --- Agregar pizza ---
    if request.method == 'POST' and 'btnAgregar' in request.form:
        if form.validate():
            tamano = form.tamano.data
            cantidad = form.cantidad.data
            precios = {'Chica': 40, 'Mediana': 80, 'Grande': 120}
            precio_tamano = precios[tamano]

            ingredientes = []
            extra = 0
            if form.jamon.data:
                ingredientes.append("Jamón")
                extra += 10
            if form.pina.data:
                ingredientes.append("Piña")
                extra += 10
            if form.champinones.data:
                ingredientes.append("Champiñones")
                extra += 10

            subtotal = (precio_tamano + extra) * cantidad

            pizza = {
                'tamano': tamano,
                'ingredientes': ', '.join(ingredientes) if ingredientes else 'Sin extra',
                'cantidad': cantidad,
                'subtotal': subtotal
            }
            detalle.append(pizza)

    # --- Quitar pizza individual ---
    if request.method == 'POST' and 'btnQuitar' in request.form:
        index = int(request.form.get("index", -1))
        if 0 <= index < len(detalle):
            detalle.pop(index)

    # --- Terminar pedido ---
    if request.method == 'POST' and 'btnTerminar' in request.form:
        if not detalle:
            mensaje = "No hay pizzas en el pedido."
        else:
            total = sum(item['subtotal'] for item in detalle)
            mensaje = f"Pedido terminado. Total a pagar: ${total}"

            fecha = datetime.now().strftime("%d-%m-%Y")

            cliente = {
                'nombre': form.nombre.data,
                'direccion': form.direccion.data,
                'telefono': form.telefono.data,
                'fecha': fecha,
                'total': total
            }

            ventas.append(cliente)
            detalle = []
            total_dia = sum(v['total'] for v in ventas)

    # --- Renderizado y guardado de cookies ---
    response = make_response(render_template(
        'pedidos.html', form=form, detalle=detalle,
        ventas=ventas, mensaje=mensaje, total_dia=total_dia))
    response.set_cookie('detalle_pizzas', json.dumps(detalle))
    response.set_cookie('cookie_ventas', json.dumps(ventas))
    return response


@app.route("/cookie_ventas")
def cookie_ventas():
    data_str = request.cookies.get("cookie_ventas")
    if not data_str:
        return jsonify({"mensaje": "No hay ventas guardadas"})
    ventas = json.loads(data_str)
    return jsonify(ventas)


if __name__ == '__main__':
    app.run(debug=True)
