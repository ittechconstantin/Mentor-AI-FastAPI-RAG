import requests

API_URL = "http://127.0.0.1:8005"


def api(metoda: str, cale: str, timeout: int = 5, **kwargs):
    try:
        r = requests.request(metoda, f"{API_URL}{cale}", timeout=timeout, **kwargs)
    except requests.exceptions.ConnectionError:
        return False, "Cannot connect to the API. Is `python s50_app.py` running in another terminal?"
    except requests.exceptions.Timeout:
        return False, "The API took too long to respond (timeout)."

    if r.status_code >= 400:
        try:
            detaliu = r.json().get("detail", r.text)
        except ValueError:
            return False, r.text

        if isinstance(detaliu, list):
            mesaje = []
            for e in detaliu:
                camp = ".".join(str(p) for p in e["loc"] if p not in ("body", "query", "path"))
                mesaje.append(f"{camp}: {e['msg']}")
            return False, "; ".join(mesaje)
        return False, str(detaliu)

    return True, (r.json() if r.content else None)
