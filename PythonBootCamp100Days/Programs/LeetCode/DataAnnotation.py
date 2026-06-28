import requests
from bs4 import BeautifulSoup


def decode_secret_message(doc_url: str) -> None:

    response = requests.get(doc_url, timeout=30)
    response.raise_for_status()

    soup = BeautifulSoup(response.text, "html.parser")

    rows = []

    # Extract table rows
    for tr in soup.find_all("tr")[1:]:
        cols = [td.get_text(strip=True) for td in tr.find_all("td")]

        if len(cols) != 3:
            continue

        try:
            x = int(cols[0])
            char = cols[1]
            y = int(cols[2])
            rows.append((x, y, char))
        except ValueError:
            continue

    if not rows:
        print("No coordinate data found.")
        return

    max_x = max(x for x, _, _ in rows)
    max_y = max(y for _, y, _ in rows)

    # Initialize grid with spaces
    grid = [
        [" " for _ in range(max_x + 1)]
        for _ in range(max_y + 1)
    ]

    # Populate grid
    for x, y, char in rows:
        grid[y][x] = char

    # Print from highest y to lowest y
    for y in range(max_y, -1, -1):
        print("".join(grid[y]).rstrip())

#decode_secret_message("https://docs.google.com/document/u/0/d/e/2PACX-1vTMOmshQe8YvaRXi6gEPKKlsC6UpFJSMAk4mQjLm_u1gmHdVVTaeh7nBNFBRlui0sTZ-snGwZM4DBCT/pub?pli=1")
decode_secret_message("https://docs.google.com/document/d/e/2PACX-1vSvM5gDlNvt7npYHhp_XfsJvuntUhq184By5xO_pA4b_gCWeXb6dM6ZxwN8rE6S4ghUsCj2VKR21oEP/pub")