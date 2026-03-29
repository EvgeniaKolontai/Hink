from flask import Flask, render_template, request, redirect, url_for

app = Flask(__name__)

menu = {
    1: {"name": "Салат Цезарь", "price": 250},
    2: {"name": "Борщ", "price": 150},
    3: {"name": "Пельмени", "price": 300},
    4: {"name": "Стейк", "price": 600},
    5: {"name": "Компот", "price": 100}
}

orders = []  # Хранение заказов для примера (в памяти)

@app.route('/', methods=['GET', 'POST'])
def index():
    if request.method == 'POST':
        order = {}
        for dish_id_str, qty_str in request.form.items():
            if dish_id_str.startswith('qty_'):
                dish_id = int(dish_id_str[4:])
                try:
                    qty = int(qty_str)
                except ValueError:
                    qty = 0
                if qty > 0:
                    order[dish_id] = qty
        
        if order:
            orders.append(order)  # "Отправка на кухню" — просто запись в список
            return redirect(url_for('kitchen', order_id=len(orders)-1))

    return render_template('index.html', menu=menu)

@app.route('/kitchen/<int:order_id>')
def kitchen(order_id):
    if 0 <= order_id < len(orders):
        order = orders[order_id]
        total = sum(menu[d]['price'] * qty for d, qty in order.items())
        return render_template('kitchen.html', order=order, menu=menu, total=total)
    return "Заказ не найден", 404

if __name__ == '__main__':
    app.run(debug=True)


