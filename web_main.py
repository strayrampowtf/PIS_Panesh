import re
from pathlib import Path
from wsgiref.simple_server import make_server

from repositories.driver_repository import DriverRepository
from storage.json_storage import JsonStorage
from web.controllers.driver_details_controller import DriverDetailsController
from web.controllers.driver_list_controller import DriverListController
from web.models.driver_details_model import DriverDetailsModel
from web.views.driver_details_view import DriverDetailsView
from web.views.driver_list_view import DriverListView


def handle_request(environ, start_response):
    path = environ["PATH_INFO"]
    match = re.fullmatch(r"/drivers/([1-9][0-9]{0,18})", path)
    source = Path(__file__).resolve().parent / "data" / "drivers_test.json"
    repository = DriverRepository(JsonStorage(source))
    headers = [("Content-Type", "text/html; charset=utf-8")]

    if environ["REQUEST_METHOD"] != "GET":
        status = "405 Method Not Allowed"
        headers.append(("Allow", "GET"))
        page = "Метод не поддерживается"
    elif path == "/":
        controller = DriverListController(repository, DriverListView())
        page = controller.show_list()
        status = "200 OK"
    elif match:
        model = DriverDetailsModel(repository)
        controller = DriverDetailsController(model, DriverDetailsView())
        try:
            page = controller.show(int(match.group(1)))
            status = "200 OK"
        except KeyError:
            status = "404 Not Found"
            page = "Водитель не найден"
    else:
        status = "404 Not Found"
        page = "Страница не найдена"

    start_response(status, headers)
    return [page.encode("utf-8")]


def main():
    with make_server("127.0.0.1", 8000, handle_request) as server:
        print("Откройте http://127.0.0.1:8000/", flush=True)
        server.serve_forever()


if __name__ == "__main__":
    main()
