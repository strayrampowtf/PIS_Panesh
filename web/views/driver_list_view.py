from html import escape


class DriverListView:
    def render(self, rows):
        table_rows = "".join(
            f'<tr><td>{driver_id}</td><td><a href="/drivers/{driver_id}" '
            f'target="_blank" rel="noopener">{escape(name)}</a></td></tr>'
            for driver_id, name in rows
        )
        return f"""<!doctype html>
<html lang="ru">
<head>
    <meta charset="utf-8">
    <meta name="viewport" content="width=device-width, initial-scale=1">
    <title>Водители | Грузовые перевозки</title>
    <style>
        body {{ margin: 0; background: #f5f7fa; color: #17283e; font: 16px Arial, sans-serif }}
        header {{ background: #17283e; color: white; font-weight: bold }}
        header div, main {{ width: min(90%, 900px); margin: auto }}
        header div {{ padding: 22px 0; border-left: 5px solid #ffb347; padding-left: 16px; box-sizing: border-box }}
        h1 {{ margin: 48px 0 24px }}
        table {{ width: 100%; background: white; border-collapse: collapse }}
        th, td {{ text-align: left; padding: 18px; border-bottom: 1px solid #dce3eb }}
        th {{ background: #e6ecf2; font-size: 14px }}
        a {{ color: #174e82; text-underline-offset: 3px }}
        th:first-child {{ width: 15% }}
    </style>
</head>
<body>
    <header><div>Грузовые перевозки</div></header>
    <main>
        <h1>Водители</h1>
        <table>
            <thead><tr><th>ID</th><th>Фамилия и инициалы</th></tr></thead>
            <tbody>{table_rows}</tbody>
        </table>
    </main>
</body>
</html>"""
