from flask import Flask, render_template, request

app = Flask(__name__)

@app.route('/admin', methods=['GET', 'POST'])
def admin():
    if request.method == 'POST':
        title = request.form.get('title')
        content = request.form.get('content')
        print(f"Получена статья: {title} - {content}")
        return "Статья добавлена!"
    
    return render_template('admin.html')

if __name__ == '__main__':
    app.run(host='127.0.0.1', port=5000)
