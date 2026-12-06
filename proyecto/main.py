def calcular_jornada(registro):
    """Calcula las horas semanales y clasifica la jornada de un recurso."""
    total_horas = sum(registro[1:])
    clasificacion = (
        "Sobretiempo" if total_horas > 40 else "Horario estándar"
    )
    return total_horas, clasificacion


def main():
    recursos = [
        ["Ana", 8, 8, 8, 8, 8],
        ["Luis", 9, 9, 8, 8, 8],
        ["Marta", 7.5, 7.5, 7.5, 7.5, 7.5],
        ["Carlos", 8, 7.5, 8, 8, 7.5],
    ]

    print("INFORME DE HORAS SEMANALES")
    print("-" * 58)
    print(f"{'Recurso':<15}{'Total de horas':<20}{'Clasificación'}")
    print("-" * 58)

    for recurso in recursos:
        total_horas, clasificacion = calcular_jornada(recurso)
        print(f"{recurso[0]:<15}{total_horas:<20g}{clasificacion}")


if __name__ == "__main__":
    main()
