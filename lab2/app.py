from flask import Flask, render_template, request
import re

app = Flask(__name__)
app.secret_key = 'sedlokpjrntggoipkjwegiop34rfgipjo234tjio0p342jioperwoipjkr32e34'


@app.route('/')
def index():
    """Главная страница с навигацией"""
    return render_template('main.html')


@app.route('/request-info', methods=['GET', 'POST'])
def request_info():
    """Страница с отображением параметров запроса"""
    url_params = dict(request.args)
    headers = dict(request.headers)
    cookies = dict(request.cookies)

    form_params = dict(request.form)

    return render_template('request_info.html',
                           url_params=url_params,
                           headers=headers,
                           cookies=cookies,
                           form_params=form_params)


@app.route('/auth-form', methods=['GET'])
def auth_form():
    """Страница с формой авторизации"""
    return render_template('auth_form.html')


@app.route('/phone-form', methods=['GET'])
def phone_form():
    """Страница с формой для ввода номера телефона"""
    return render_template('phone_form.html')


@app.route('/phone-validate', methods=['POST'])
def phone_validate():
    """Валидация номера телефона"""
    phone_input = request.form.get('phone', '')
    error_message = None
    formatted_phone = None
    is_valid = False

    if phone_input:
        cleaned = re.sub(r'[\s\(\)\-\.\+]', '', phone_input)

        if not re.match(r'^[\d\s\(\)\-\.\+]+$', phone_input):
            error_message = 'Недопустимый ввод. В номере телефона встречаются недопустимые символы.'
        elif len(cleaned) not in [10, 11]:
            error_message = 'Недопустимый ввод. Неверное количество цифр.'
        else:
            if len(cleaned) == 11:
                if not (phone_input.startswith('+7') or phone_input.startswith('8') or
                        cleaned.startswith('7') or cleaned.startswith('8')):
                    error_message = 'Недопустимый ввод. Неверное количество цифр.'
                else:
                    is_valid = True
            elif len(cleaned) == 10:
                is_valid = True

            if is_valid:
                if len(cleaned) == 11:
                    if cleaned.startswith('7') or cleaned.startswith('8'):
                        digits = cleaned[1:]
                    else:
                        digits = cleaned
                else:
                    digits = cleaned
                formatted_phone = f"8-{digits[:3]}-{digits[3:6]}-{digits[6:8]}-{digits[8:]}"

    return render_template('phone_result.html',
                           phone_input=phone_input,
                           formatted_phone=formatted_phone,
                           error_message=error_message,
                           is_valid=is_valid)


if __name__ == '__main__':
    app.run(debug=True, port=5000)