import requests
import sys
import time
from rich import print
from rich.console import Console
from rich.table import Table

console = Console()

def fetch_ip_data(ip):
    try:
        response = requests.get(f"http://ip-api.com/json/{ip}?fields=status,message,continent,country,regionName,city,zip,lat,lon,isp,org,as,query")
        data = response.json()
        if data['status'] == 'success':
            return data
        else:
            console.print(f"[red]Erro:[/] {data['message']}")
            return None
    except Exception as e:
        console.print(f"[red]Erro de conexão:[/] {e}")
        return None

def display_data(data):
    table = Table(title=f"Geolocalização de IP: {data['query']}", show_lines=True)
    table.add_column("Campo", style="cyan", no_wrap=True)
    table.add_column("Valor", style="magenta")

    for key, label in {
        "continent": "Continente",
        "country": "País",
        "regionName": "Região",
        "city": "Cidade",
        "zip": "CEP",
        "lat": "Latitude",
        "lon": "Longitude",
        "isp": "ISP",
        "org": "Organização",
        "as": "AS",
    }.items():
        table.add_row(label, str(data[key]))

    console.print(table)

if __name__ == "__main__":
    if len(sys.argv) != 2:
        console.print("[yellow]Uso:[/] python ip-tracker.py [IP ou domínio]")
        sys.exit(1)

    ip = sys.argv[1]
    console.print("[bold green]Consultando...[/]")
    time.sleep(1)
    result = fetch_ip_data(ip)
    if result:
        display_data(result)
