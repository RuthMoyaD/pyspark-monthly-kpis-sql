import csv
import random
from datetime import date, timedelta
from pathlib import Path

random.seed(42)

RAW_DIR = Path("data/raw")
RAW_DIR.mkdir(parents=True, exist_ok=True)

PRODUCTOS = [
    (1, "Portátil Pro 14", "Informática", 950.00),
    (2, "Monitor 27'' 4K", "Informática", 320.50),
    (3, "Teclado Mecánico", "Periféricos", 79.99),
    (4, "Ratón Inalámbrico", "Periféricos", 35.00),
    (5, "Auriculares ANC", "Audio", 149.90),
    (6, "Altavoz Bluetooth", "Audio", 59.95),
    (7, "Webcam Full HD", "Periféricos", 45.00),
    (8, "SSD Externo 1TB", "Almacenamiento", 89.00),
    (9, "Disco Duro 4TB", "Almacenamiento", 110.00),
    (10, "Hub USB-C", "Accesorios", 29.99),
    (11, "Soporte Portátil", "Accesorios", 24.50),
    (12, "Silla Ergonómica", "Oficina", 210.00),
    (13, "Lámpara LED Escritorio", "Oficina", 34.00),
    (14, "Tablet 11''", "Informática", 399.00),
    (15, "Micrófono USB", "Audio", 68.50),
]


def generar_productos():
    ruta = RAW_DIR / "productos.csv"
    with open(ruta, mode="w", newline="", encoding="utf-8") as f:
        writer = csv.writer(f)
        writer.writerow(["producto_id", "nombre_producto", "categoria", "precio_unitario"])
        writer.writerows(PRODUCTOS)
    print(f" Generado {ruta} ({len(PRODUCTOS)} productos)")


def generar_ventas(num_ventas=500):
    ruta = RAW_DIR / "ventas.csv"
    fecha_inicio = date(2026, 1, 1)
    dias_totales = 360  # Todo el año 2026 aprox.

    filas = []
    for i in range(1, num_ventas + 1):
        venta_id = f"V{i:04d}"
        fecha = fecha_inicio + timedelta(days=random.randint(0, dias_totales))
        producto_id = random.choice([p[0] for p in PRODUCTOS])
        cantidad = random.randint(1, 5)
        cliente_id = f"C{random.randint(1, 120):03d}"
        filas.append([venta_id, fecha.isoformat(), producto_id, cantidad, cliente_id])

    # errores
    filas.append(["V9001", "2026-03-15", 1, -2, "C010"])

    filas.append(["V9002", "2026-05-20", 3, 0, "C025"])
    
    filas.append(["V9003", "2026-07-08", "", 1, "C033"])
   
    filas.append(["V9004", "", 5, 2, "C041"])
   
    filas.append(filas[0])
    filas.append(filas[10])

    random.shuffle(filas)

    with open(ruta, mode="w", newline="", encoding="utf-8") as f:
        writer = csv.writer(f)
        writer.writerow(["venta_id", "fecha", "producto_id", "cantidad", "cliente_id"])
        writer.writerows(filas)

    print(f" Generado {ruta} ({len(filas)} filas, incluye 6 fallos intencionales)")


if __name__ == "__main__":
    generar_productos()
    generar_ventas(num_ventas=500)
