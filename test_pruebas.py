import asyncio
import json
import os
from fastmcp import Client
from server import mcp
from database import init_db

DB_FILE = "inventory.db"


def mostrar(titulo, resultado):
    print(f"\n{'=' * 60}")
    print(f"  {titulo}")
    print(f"{'=' * 60}")
    if isinstance(resultado, (dict, list)):
        print(json.dumps(resultado, indent=2, ensure_ascii=False))
    else:
        print(resultado)


def extraer_texto(result):
    return result.content[0].text


def extraer_json(result):
    return json.loads(result.content[0].text)


def extraer_lista(result):
    return [json.loads(item.text) for item in result.content]


async def ejecutar_pruebas():
    if os.path.exists(DB_FILE):
        os.remove(DB_FILE)
    init_db()

    client = Client(mcp)
    async with client:
        productos = [
            ("Teclado mecanico", "Perifericos", 25, 120000),
            ("Mouse inalambrico", "Perifericos", 40, 65000),
            ("Monitor 24 pulgadas", "Pantallas", 12, 480000),
            ("Memoria RAM 16GB", "Componentes", 0, 230000),
            ("Disco SSD 1TB", "Almacenamiento", 18, 310000),
            ("Audifonos diadema", "Perifericos", 30, 95000),
        ]

        print("\nPRUEBA 1: Crear productos")
        print("=" * 60)
        for nombre, categoria, cantidad, precio in productos:
            resultado = await client.call_tool(
                "crear_producto",
                {"nombre": nombre, "categoria": categoria, "cantidad": cantidad, "precio": precio},
            )
            print(f"  {nombre}: {extraer_texto(resultado)}")

        resultado = await client.call_tool("consultar_producto", {"id": 3})
        mostrar("PRUEBA 2: Consultar producto (ID 3)", extraer_json(resultado))

        resultado = await client.call_tool("actualizar_producto", {"id": 1, "cantidad": 50})
        mostrar("PRUEBA 3: Actualizar producto (ID 1, cantidad -> 50)", extraer_texto(resultado))

        resultado = await client.call_tool("eliminar_producto", {"id": 6})
        mostrar("PRUEBA 4: Eliminar producto (ID 6)", extraer_texto(resultado))

        resultado = await client.call_tool("listar_productos", {})
        mostrar("PRUEBA 5: Listar todos los productos", extraer_lista(resultado))

        resultado = await client.call_tool("calcular_valor_total_inventario", {})
        mostrar("PRUEBA 6: Valor total del inventario", extraer_json(resultado))

        resultado = await client.call_tool("productos_agotados", {})
        mostrar("PRUEBA 7: Productos agotados", extraer_lista(resultado))

        resultado = await client.call_tool("producto_mas_costoso", {})
        mostrar("PRUEBA 8: Producto mas costoso", extraer_json(resultado))

        resultado = await client.call_tool("estadisticas_inventario", {})
        mostrar("PRUEBA 9: Estadisticas del inventario", extraer_json(resultado))

    print(f"\n{'=' * 60}")
    print("  Todas las pruebas finalizaron correctamente")
    print(f"{'=' * 60}\n")


if __name__ == "__main__":
    asyncio.run(ejecutar_pruebas())
