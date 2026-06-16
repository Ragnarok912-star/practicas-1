from conexion_bd import ejecutar_consulta, ejecutar_transaccion

sql = "select *from cliente;"

resultado = ejecutar_consulta(sql)

if resultado:
    for fila in resultado:
        print(f"id: {fila[0]}, nombre: {fila[1]}, edad: {fila[2]}")
else:    print("No se encontraron clientes.")