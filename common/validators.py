from datetime import date, datetime
from rest_framework.exceptions import ValidationError


def validate_user_age(request):
    token = request.auth
    birthdate_str = token.get('birthdate') if hasattr(token, 'get') else None

    if not birthdate_str:
        raise ValidationError('Укажите дату рождения, чтобы создать продукт.')

    birthdate = datetime.strptime(birthdate_str, '%Y-%m-%d').date()
    today = date.today()
    age = today.year - birthdate.year - (
        (today.month, today.day) < (birthdate.month, birthdate.day)
    )

    if age < 18:
        raise ValidationError('Вам должно быть 18 лет, чтобы создать продукт.')
