def sistema_cine():
    
    peliculas = ["Spider-Man", "Batman", "Avatar"]
    precios = {
        "Spider-Man": 5000,
        "Batman": 6000,
        "Avatar": 7000
    }

    print("Bienvenido al Cine de la Universidad")
    print("Cartelera disponible:")
    
    
    for i in range(len(peliculas)):
        print(f"{i + 1}. {peliculas[i]}")

    try:
        
        opcion = int(input("Elija el número de la película que desea ver: "))
        
      
        indice = opcion - 1
        pelicula_seleccionada = peliculas[indice]
        
        cantidad = int(input(f"¿Cuántas boletas desea para {pelicula_seleccionada}?: "))

        if cantidad <= 0:
            print("Error: Debe comprar al menos una boleta.")
        else:
         
            precio_unitario = precios[pelicula_seleccionada]
            total = precio_unitario * cantidad
            
           
            resumen = (pelicula_seleccionada, cantidad, total)

            print("\nRESUMEN DE COMPRA ")
            print(f"Película: {resumen[0]}")
            print(f"Cantidad: {resumen[1]}")
            print(f"Total a pagar: ${resumen[2]}")

    except ValueError:
        print("Error: Por favor, ingrese solo números enteros.")
    except IndexError:
        print("Error: Esa película no está en la lista.")
    except Exception as e:
        print(f"Ocurrió un error inesperado: {e}")


sistema_cine()