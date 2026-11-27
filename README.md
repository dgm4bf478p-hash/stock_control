# Қоймадағы тауар қалдығын бақылау

Django-қосымша: қойма қызметкері тауардың атауын, ағымдағы санын және ең аз қор
мөлшерін тіркейді. Саны ең аз қордан аз немесе оған тең тауар тізімде **«Қор аз»**
деп белгіленеді.

## Жергілікті іске қосу

```bash
python -m venv .venv
source .venv/bin/activate        # Windows: .venv\Scripts\activate
python -m pip install -r requirements.txt
cp .env.example .env             # Windows: copy .env.example .env
python -c "from django.core.management.utils import get_random_secret_key; print(get_random_secret_key())"
# шыққан мәнді .env ішіндегі SECRET_KEY= артына қойыңыз
python manage.py migrate
python manage.py runserver
```

## Конфигурация

| Айнымалы | Сипаттама |
| --- | --- |
| `SECRET_KEY` | құпия кілт (міндетті) |
| `DEBUG` | `True` жергілікті, `False` бұлтта |
| `ALLOWED_HOSTS` | үтірмен бөлінген хосттар |
| `DATABASE_URL` | PostgreSQL URL (Render). Жоқ болса — SQLite |

## Журнал

| Оқиға | Деңгей |
| --- | --- |
| Тауар сәтті тіркелді | INFO |
| Тауар қоры азайды (өзгерту кезінде) | WARNING |
| Қор аз (тіркеу кезінде шектен аспаса) | WARNING |
| Форма тексеруден өтпеді | WARNING |

## Render-ге деплой
Build Command: `bash build.sh`
Start Command: `gunicorn config.wsgi:application --bind 0.0.0.0:$PORT`
Environment: `SECRET_KEY`, `DEBUG=False`, `ALLOWED_HOSTS`, `DATABASE_URL`.

## Сілтемелер
- GitHub: _<сілтемені қойыңыз>_
- Render: _<сілтемені қойыңыз>_
