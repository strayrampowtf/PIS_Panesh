from html import escape


class DriverDetailsView:
    def render(self, driver_id, last_name, first_name, patronymic, experience_years):
        return f"""<!doctype html>
<html lang="ru">
<head>
    <meta charset="utf-8">
    <meta name="viewport" content="width=device-width, initial-scale=1">
    <title>{escape(last_name)} | Карточка водителя</title>
    <style>
        body {{ margin: 0; background: #f5f7fa; color: #17283e; font: 16px Arial, sans-serif }}
        header {{ background: #17283e; color: white; font-weight: bold }}
        header div, main {{ width: min(90%, 640px); margin: auto }}
        header div {{ padding: 22px 16px; border-left: 5px solid #ffb347; box-sizing: border-box }}
        h1 {{ margin: 48px 0 24px; font-size: 28px }}
        dl {{ display: grid; grid-template-columns: 42% 58%; background: white }}
        dt, dd {{ margin: 0; padding: 16px; border-bottom: 1px solid #dce3eb; overflow-wrap: anywhere }}
        dt {{ background: #e6ecf2 }}
        a {{ color: #174e82 }}
    </style>
</head>
<body>
    <header><div>Грузовые перевозки</div></header>
    <main>
        <h1>Карточка водителя № {driver_id}</h1>
        <dl>
            <dt>Фамилия</dt><dd>{escape(last_name)}</dd>
            <dt>Имя</dt><dd>{escape(first_name)}</dd>
            <dt>Отчество</dt><dd>{escape(patronymic)}</dd>
            <dt>Стаж, лет</dt><dd>{experience_years}</dd>
        </dl>
        <a href="/">К списку водителей</a>
    </main>
</body>
</html>"""
