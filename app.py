from flask import Flask, render_template, redirect, url_for
from mysql.connector import connection

app = Flask(__name__)

def conexao():
    return connection.MySQLConnection (
            user = 'root',
            password = 'labinfo',
            database = 'academico',
            host = '127.0.0.1'
        )

@app.route('/')
def redirecionar():
    return redirect(url_for('q1'))

@app.route('/q1')
def q1():
    cnx = conexao()
    cursor = cnx.cursor(dictionary=True)

    sql = "SELECT nome, cidade FROM alunos ORDER BY nome ASC;"
    cursor.execute(sql)
    resultado = cursor.fetchall()
    return render_template('q1.html', banco=resultado)

@app.route('/q2')
def q2():
    cnx = conexao()
    cursor = cnx.cursor(dictionary=True)

    sql = "SELECT aluno_id, nome, email FROM alunos WHERE nome LIKE 'A%';"
    cursor.execute(sql)
    resultado = cursor.fetchall()
    return render_template('q2.html', banco=resultado)

@app.route('/q3')
def q3():
    cnx = conexao()
    cursor = cnx.cursor(dictionary=True)

    sql = "SELECT nome, cidade, nota_media FROM alunos WHERE nota_media > 8.0;"
    cursor.execute(sql)
    resultado = cursor.fetchall()
    return render_template('q3.html', banco=resultado)

@app.route('/q4')
def q4():
    cnx = conexao()
    cursor = cnx.cursor(dictionary=True)

    sql = "SELECT nome, nota_media FROM alunos WHERE nota_media < 7.0;"
    cursor.execute(sql)
    resultado = cursor.fetchall()
    return render_template('q4.html', banco=resultado)

@app.route('/q5')
def q5():
    cnx = conexao()
    cursor = cnx.cursor(dictionary=True)

    sql = "SELECT COUNT(*) AS total_alunos_natal FROM alunos WHERE cidade = 'Natal';"
    cursor.execute(sql)
    resultado = cursor.fetchall()
    return render_template('q5.html', banco=resultado)

@app.route('/q6')
def q6():
    cnx = conexao()
    cursor = cnx.cursor(dictionary=True)

    sql = """
    SELECT 
        alunos.nome AS aluno_nome, 
        cursos.nome AS curso_nome, 
        matriculas.status AS matricula_status
    FROM matriculas
    JOIN alunos ON matriculas.aluno_id = alunos.aluno_id
    JOIN cursos ON matriculas.curso_id = cursos.curso_id;
    """
    cursor.execute(sql)
    resultado = cursor.fetchall()
    return render_template('q6.html', banco=resultado)

@app.route('/q7')
def q7():
    cnx = conexao()
    cursor = cnx.cursor(dictionary=True)

    sql = "SELECT alunos.nome AS aluno_nome, cursos.nome AS curso_nome, matriculas.data_matricula AS matricula_data " \
    "FROM matriculas " \
    "JOIN alunos ON matriculas.aluno_id = alunos.aluno_id " \
    "JOIN cursos ON matriculas.curso_id = cursos.curso_id " \
    "WHERE matriculas.status = 'Ativa' AND cursos.preco > 700;"

    cursor.execute(sql)
    resultado = cursor.fetchall()
    return render_template('q7.html', banco=resultado)

@app.route('/q8')
def q8():
    cnx = conexao()
    cursor = cnx.cursor(dictionary=True)

    sql = "SELECT alunos.nome AS aluno_nome, cursos.nome AS curso_nome, matriculas.status AS matricula_status " \
    "FROM matriculas " \
    "JOIN alunos ON matriculas.aluno_id = alunos.aluno_id " \
    "JOIN cursos ON matriculas.curso_id = cursos.curso_id " \
    "WHERE cursos.area LIKE '%Tecnologia%';"

    cursor.execute(sql)
    resultado = cursor.fetchall()
    return render_template('q8.html', banco=resultado)

@app.route('/q9')
def q9():
    cnx = conexao()
    cursor = cnx.cursor(dictionary=True)

    sql = "SELECT cidade, COUNT(*) AS total_alunos " \
    "FROM alunos " \
    "GROUP BY cidade ORDER BY total_alunos DESC;"

    cursor.execute(sql)
    resultado = cursor.fetchall()
    return render_template('q9.html', banco=resultado)

@app.route('/q10')
def q10():
    cnx = conexao()
    cursor = cnx.cursor(dictionary=True)

    sql = "SELECT cursos.nome AS curso_nome, COUNT(matriculas.matricula_id) AS total_matriculas, SUM(CASE WHEN matriculas.status = 'Concluída' THEN 1 ELSE 0 END) AS matriculas_concluidas " \
    "FROM cursos " \
    "LEFT JOIN matriculas ON cursos.curso_id = matriculas.curso_id " \
    "GROUP BY cursos.nome;"

    cursor.execute(sql)
    resultado = cursor.fetchall()
    return render_template('q10.html', banco=resultado)