import requests

base_url = "https://ru.yougile.com"


def get_token():
    # данные направлены в сообщении к дз
    creds = {
        "login": "",
        "password": "",
        "companyId": "",
    }
    resp = requests.post(base_url + "/api-v2/auth/keys", json=creds)
    resp.raise_for_status()
    return resp.json()["key"]


def get_projects_list(token):
    headers = {"Authorization": f"Bearer {token}"}
    resp = requests.get(base_url + "/api-v2/projects", headers=headers)
    resp.raise_for_status()
    return resp.json()["content"]


def create_projects(token, title):
    resp = requests.post(
        base_url + "/api-v2/projects",
        headers={"Authorization": f"Bearer {token}"},
        json={"title": title},
    )
    resp.raise_for_status()
    return resp.json()["id"]


def get_project_by_id(token, project_id):
    headers = {"Authorization": f"Bearer {token}"}
    return requests.get(
        f"{base_url}/api-v2/projects/{project_id}",
        headers=headers)


def delete_project(token, project_id):
    """Помечаем проект как удалённый"""
    resp = requests.put(
        f"{base_url}/api-v2/projects/{project_id}",
        headers={"Authorization": f"Bearer {token}"},
        json={"deleted": True},
    )
    resp.raise_for_status()


def test_edit_positive():
    token = get_token()

    project_id = create_projects(token,
        "Проект - Обручальные кольца 'Братство кольца'")

    new_title = "Братство кольца — может лучше в Мордор"
    resp = requests.put(
        f"{base_url}/api-v2/projects/{project_id}",
        headers={"Authorization": f"Bearer {token}"},
        json={"title": new_title},
    )
    assert resp.status_code == 200, f"Ожидался 200, получен {resp.status_code}"
    assert resp.json()["id"] == project_id
    delete_project(token, project_id)


def test_edit_negative_wrong_id():
    token = get_token()

    fake_id = "12000000-5400-4000-8000-000000000005"

    resp = requests.put(
        f"{base_url}/api-v2/projects/{fake_id}",
        headers={"Authorization": f"Bearer {token}"},
        json={"title": "Название придумаю позже"},
    )
    assert resp.status_code == 404, f"Ожидался 404, получен {resp.status_code}"


def test_create_and_get_project_positive():
    token = get_token()

    title = "Проект о похудения 'Унесённые ветром'"
    project_id = create_projects(token, title)

    resp = get_project_by_id(token, project_id)

    assert resp.status_code == 200, f"Ожидался 200, получен {resp.status_code}"

    data = resp.json()

    assert data["title"] == title, "Названия не совпали"
    assert data["id"] == project_id, "ID в ответе не совпадает с созданным"
    delete_project(token, project_id)


def test_get_project_negative_wrong_id():
    token = get_token()

    fake_id = "00000000-0000-4000-8000-000000000000"

    resp = get_project_by_id(token, fake_id)

    assert resp.status_code == 404, f"Ожидался 404, получен {resp.status_code}"


def test_add_new_projects_positive():
    token = get_token()

    body_before = get_projects_list(token)
    len_before = len(body_before)

    project_id = create_projects(token,
        "Проект о похудении 'Унесённые ветром'")

    body_after = get_projects_list(token)
    len_after = len(body_after)

    assert (
        len_after == len_before + 1
    ), f"Ожидалось {len_before + 1}, получено {len_after}"
    delete_project(token, project_id)


def test_add_new_projects_negative_empty_title():
    token = get_token()

    resp = requests.post(
        base_url + "/api-v2/projects",
        headers={"Authorization": f"Bearer {token}"},
        json={"title": ""},
    )
    assert resp.status_code == 400, f"Ожидался 400, получен {resp.status_code}"
