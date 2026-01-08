from flask import Flask, render_template, request

# 1. PRIMEIRO: Crie o 'app'
app = Flask(__name__)

# 2. DEPOIS: Defina as rotas usando o 'app' criado acima
@app.route('/formulario')
def formulario():
    return render_template('formulario.html')

@app.route('/enviaformulario', methods=["GET", "POST"])
def envia_formulario():
    if request.method == "POST":
        nome = request.form['nome_pessoa']
        idade = request.form['idade_pessoa']
        return render_template('formulario.html', nome=nome, idade=idade)

# 3. POR FIM: Rode o app
if __name__ == "__main__":
    app.run(debug=True)