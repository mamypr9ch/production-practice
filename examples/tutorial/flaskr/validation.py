
def validate_post(title, body):
    """Проверяет заголовок и текст публикации."""
    errors = {}

    title = title.strip()

    if len(title) < 5 or len(title) > 120:
        errors["title"] = "Заголовок должен содержать от 5 до 120 символов."

    if len(body) < 20:
        errors["body"] = "Текст должен содержать не менее 20 символов."

    return errors
