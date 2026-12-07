"""Videoteca digital: filtra películas por calificación y año."""

catalogo = [
	["El viaje de Chihiro", 2001, 8.6, "Animación"],
	["El padrino", 1972, 9.2, "Drama"],
	["Parásitos", 2019, 8.5, "Suspenso"],
	["Interestelar", 2014, 8.7, "Ciencia ficción"],
	["Coco", 2017, 8.4, "Animación"],
	["Casablanca", 1942, 8.5, "Romance"],
	["Matrix", 1999, 8.7, "Ciencia ficción"],
	["Gladiador", 2000, 8.5, "Acción"],
]

def mostrar_catalogo(catalogo):
	print("=== VIDEOTECA DIGITAL ===")
	print(f"{'Título':<24} {'Año':<6} {'Calificación':<13} Género")
	print("-" * 65)
	for pelicula in catalogo:
		print(f"{pelicula[0]:<24} {pelicula[1]:<6} {pelicula[2]:<13.1f} {pelicula[3]}")

def pedir_criterios():
	while True:
		try:
			umbral_calificacion = float(input("\nCalificación mínima (1.0–10.0): "))
			if 1.0 <= umbral_calificacion <= 10.0:
				break
			print("Error: el valor debe estar entre 1.0 y 10.0.")
		except ValueError:
			print("Error: ingrese un valor numérico.")

	while True:
		try:
			anio_limite = int(input("Año límite (1900–2026): "))
			if 1900 <= anio_limite <= 2026:
				break
			print("Error: el año debe estar entre 1900 y 2026.")
		except ValueError:
			print("Error: ingrese un año entero.")

	return umbral_calificacion, anio_limite


def filtrar_peliculas(catalogo, umbral_calificacion, anio_limite):
	coincidencias = []
	for pelicula in catalogo:
		if pelicula[2] >= umbral_calificacion and pelicula[1] >= anio_limite:
			coincidencias.append(pelicula)
	return coincidencias


def mostrar_resultados(coincidencias):
	print("\n=== INFORME DE RESULTADOS ===")
	if coincidencias:
		print("Películas que cumplen ambos criterios:")
		for titulo, anio, calificacion, genero in coincidencias:
			print(f"- {titulo} ({anio}) | Calificación: {calificacion:.1f} | Género: {genero}")
	else:
		print("No se encontraron películas que cumplan ambos criterios.")
	print(f"Total de coincidencias: {len(coincidencias)}")


mostrar_catalogo(catalogo)
umbral_calificacion, anio_limite = pedir_criterios()
coincidencias = filtrar_peliculas(catalogo, umbral_calificacion, anio_limite)
mostrar_resultados(coincidencias)
