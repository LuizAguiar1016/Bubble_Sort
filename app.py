from flask import Flask, request, render_template_string, url_for

app = Flask(__name__)

def bubble_sort(lista):
    n = len(lista)
    for i in range(n):
        for j in range(0, n-i-1):
            if lista[j] > lista[j+1]:
                lista[j], lista[j+1] = lista[j+1], lista[j]
    return lista

@app.route('/', methods=['GET', 'POST'])
def home():
    resultado = ''
    if request.method == 'POST':
        numeros = request.form.get('numeros')
        try:
            lista = [int(x.strip()) for x in numeros.split(',')]
            lista_ordenada = bubble_sort(lista)
            resultado = f'Números ordenados: {lista_ordenada}'
        except:
            resultado = 'Digite apenas números separados por vírgula.'

    return render_template_string(f"""
    <html>
    <head>
        <title>Bubble Sort</title>
        <link rel="stylesheet" href="{url_for('static', filename='style.css')}">
    </head>
    <body>
        <h1>Bubble Sort</h1>
        <p>Digite vários números para ordenar</p>
        <form method="POST">
            <input type="text" name="numeros" placeholder="Ex: 3,2,1,5,4">
            <button type="submit">Ordenar</button>
        </form>
        <p class="resultado">{resultado}</p>
    </body>
    </html>
    """)

if __name__ == '__main__':
    app.run(debug=True)
