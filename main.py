def main():
  print("Hello learners!")

import requests

API_URL = "https://api-colombia.com/api/v1/TypicalDish"


def dish_fetch(num):
    """Consulta un platillo típico en API Colombia por su ID y devuelve un diccionario."""
    response = requests.get(f"{API_URL}/{num}", timeout=10)
    response.raise_for_status()

    data = response.json()

    return {
        "id": data.get("id", num),
        "name": data.get("name", "Sin nombre"),
        "descripcion": data.get("description", "Sin descripción"),
        "ingredientes": data.get("ingredients", "No especificados"),
        "imagen": data.get("imageUrl", ""),
        "departamento_id": data.get("departmentId"),
    }


def mostrar_platillo(platillo):
    """Imprime en consola la información del platillo de forma clara."""
    print("\n" + "=" * 50)
    print(f"🍽️  #{platillo['id']} — {platillo['name']}")
    print("=" * 50)
    print(f"📝 Descripción:\n{platillo['descripcion']}")
    if platillo["ingredientes"]:
        print(f"\n🧂 Ingredientes:\n{platillo['ingredientes']}")
    if platillo["imagen"]:
        print(f"\n🖼️  Imagen: {platillo['imagen']}")
    print("=" * 50 + "\n")


def main():
    print("🇨🇷 ¡Bienvenido al Menú de Platillos Típicos (API Colombia)!")
    print("Ingresa un número de ID (por ejemplo: 1, 2, 3...) o escribe 'salir'.\n")

    while True:
        entrada = input("ID del platillo: ").strip()

        if entrada.lower() in ("salir", "exit", "q"):
            print("¡Hasta luego! Gracias por probar el menú.")
            break

        if not entrada.isdigit():
            print("⚠️  Escribe un número entero válido (ejemplo: 1).")
            continue

        num = int(entrada)

        try:
            platillo = dish_fetch(num)
            mostrar_platillo(platillo)
        except requests.exceptions.HTTPError as err:
            if err.response is not None and err.response.status_code == 404:
                print(f"❌ No existe un platillo con el ID {num}.")
            else:
                print(f"❌ Error HTTP al consultar la API: {err}")
        except requests.exceptions.RequestException as err:
            print(f"❌ Error de conexión: {err}")




if __name__=="__main__":
  main()