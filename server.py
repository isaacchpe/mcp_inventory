from mcp.server.fastmcp import FastMCP
import sqlite3
from database import init_db, DB_NAME

init_db()

mcp = FastMCP("InventarioDB")


def get_connection():
    return sqlite3.connect(DB_NAME)


@mcp.tool()
def crear_producto(nombre: str, categoria: str, cantidad: int, precio: float) -> str:
    conn = get_connection()
    cursor = conn.cursor()
    cursor.execute(
        "INSERT INTO productos (nombre, categoria, cantidad, precio) VALUES (?, ?, ?, ?)",
        (nombre, categoria, cantidad, precio),
    )
    conn.commit()
    conn.close()
    return "Producto creado exitosamente"


@mcp.tool()
def consultar_producto(id: int) -> dict:
    conn = get_connection()
    cursor = conn.cursor()
    cursor.execute("SELECT id, nombre, categoria, cantidad, precio FROM productos WHERE id = ?", (id,))
    row = cursor.fetchone()
    conn.close()
    if row:
        return {"id": row[0], "nombre": row[1], "categoria": row[2], "cantidad": row[3], "precio": row[4]}
    return {"error": "Producto no encontrado"}


@mcp.tool()
def actualizar_producto(id: int, cantidad: int) -> str:
    conn = get_connection()
    cursor = conn.cursor()
    cursor.execute("UPDATE productos SET cantidad = ? WHERE id = ?", (cantidad, id))
    conn.commit()
    conn.close()
    return "Producto actualizado correctamente"


@mcp.tool()
def eliminar_producto(id: int) -> str:
    conn = get_connection()
    cursor = conn.cursor()
    cursor.execute("DELETE FROM productos WHERE id = ?", (id,))
    conn.commit()
    conn.close()
    return "Producto eliminado correctamente"


@mcp.tool()
def listar_productos() -> list:
    conn = get_connection()
    cursor = conn.cursor()
    cursor.execute("SELECT id, nombre, categoria, cantidad, precio FROM productos")
    rows = cursor.fetchall()
    conn.close()
    return [{"id": r[0], "nombre": r[1], "categoria": r[2], "cantidad": r[3], "precio": r[4]} for r in rows]


if __name__ == "__main__":
    mcp.run()
