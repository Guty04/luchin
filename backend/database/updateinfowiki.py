import json
from ipaddress import IPv4Network
from re import findall
from requests import get
from typing import List
from pydantic import EmailStr
from bs4 import BeautifulSoup

NETWORK_JSON_PATH = "network.json"
URL = "https://wiki.psi.unc.edu.ar/index.php?title=Asignaci%C3%B3n_de_Redes"

# Colores que se van a rotar para cada entrada nueva
COLORS = ["text-red-200", "text-blue-200", "text-green-200", "text-yellow-200"]

def find_emails(text: str) -> List[str]:
    pattern = r"[a-zA-Z0-9._%+-]+@[a-zA-Z0-9.-]+\.[a-zA-Z]{2,}"
    return findall(pattern, text)

def get_network_info() -> bytes | None:
    response = get(URL)
    if response.status_code != 200:
        return None
    return response.content

def extract_network_info(content: bytes) -> List[dict]:
    soup = BeautifulSoup(content, "html.parser")
    table = soup.find("table")
    if not table:
        return []

    info = []
    rows = table.find_all("tr")
    for row in rows:
        cells = row.find_all("td")
        if len(cells) < 5:
            continue

        try:
            IPv4Network(cells[0].text.strip())
        except ValueError:
            continue

        emails = find_emails(cells[4].text)
        if not emails or len(cells[1].text.strip()) < 1:
            continue

        raw_name = cells[1].text.strip()
        akronym = raw_name.split()[0].upper() if len(raw_name.split()) > 1 else raw_name.upper()

        info.append({
            "network": cells[0].text.strip(),
            "name": raw_name,
            "akronym": akronym,
            "owners": emails,
        })

    return info

def update_network_json(extracted_info: List[dict]):
    try:
        with open(NETWORK_JSON_PATH, "r", encoding="utf-8") as f:
            current_data = json.load(f)
    except FileNotFoundError:
        current_data = []

    # Convertimos current_data a dict por network para fácil actualización
    current_dict = {entry["network"]: entry for entry in current_data}

    updated_data = []
    color_index = 0

    for entry in extracted_info:
        network = entry["network"]
        if network in current_dict:
            existing_entry = current_dict[network]
            # Actualizamos owners si cambiaron
            if set(existing_entry.get("owners", [])) != set(entry["owners"]):
                existing_entry["owners"] = entry["owners"]
            updated_data.append(existing_entry)
        else:
            # Asignamos color rotativo para entradas nuevas
            entry["color"] = COLORS[color_index % len(COLORS)]
            color_index += 1
            updated_data.append(entry)

    with open(NETWORK_JSON_PATH, "w", encoding="utf-8") as f:
        json.dump(updated_data, f, indent=4, ensure_ascii=False)

def main():
    content = get_network_info()
    if not content:
        print("No se pudo obtener la información de la URL.")
        return

    extracted_info = extract_network_info(content)
    if not extracted_info:
        print("No se extrajo ninguna información de la página.")
        return

    update_network_json(extracted_info)
    print(f"network.json actualizado con {len(extracted_info)} entradas.")

if __name__ == "__main__":
    main()
