# main.py
# Simulador de Estrategia Básica de Blackjack - Interfaz por consola
# Por: mrjuangimenez-gif
from strategy import HARD_STRATEGY, SOFT_STRATEGY, PAIR_STRATEGY

def obtener_valor_mano(cartas):
    total = 0
    tiene_as = False
    for carta in cartas:
        if carta in ['J', 'Q', 'K']:
            total += 10
        elif carta == 'A':
            tiene_as = True
            total += 11
        else:
            total += int(carta)
    return total, tiene_as

def clasificar_mano(cartas):
    if len(cartas) != 2:
        total, tiene_as = obtener_valor_mano(cartas)
        if tiene_as and total > 21:
            total_sin_as = sum(10 if c in ['J','Q','K'] else 1 if c=='A' else int(c) for c in cartas)
            return "hard", total_sin_as
        return "hard", total

    c1, c2 = cartas[0], cartas[1]
    
    # Pares
    if c1 == c2 or (c1 in ['10','J','Q','K'] and c2 in ['10','J','Q','K']):
        return "pair", c1

    # Mano suave (con As)
    if c1 == 'A' or c2 == 'A':
        otra = c2 if c1 == 'A' else c1
        valor_otra = 10 if otra in ['10','J','Q','K'] else int(otra)
        return "soft", 10 + valor_otra  # A + otra = 11 + valor_otra

    # Mano dura
    total, _ = obtener_valor_mano(cartas)
    return "hard", total

def main():
    print("🃏 SIMULADOR DE ESTRATEGIA BÁSICA DE BLACKJACK")
    print("Desarrollado para: mrjuangimenez-gif")
    print("Reglas: 6 barajas, S17, DAS, sin rendición.")
    print("-" * 50)

    while True:
        try:
            entrada = input("\nTu mano (ej: 10,6 o A,8 o 8,8): ").strip()
            if entrada.lower() == 'salir':
                print("👋 ¡Hasta luego!")
                break

            cartas = [c.strip().upper() for c in entrada.split(',')]
            carta_crupier = input("Carta del crupier (2-10,J,Q,K,A): ").strip().upper()
            if carta_crupier == '11':
                carta_crupier = 'A'
            if carta_crupier in ['J', 'Q', 'K', 'A']:
                up = carta_crupier
            else:
                up = carta_crupier

            tipo, valor = clasificar_mano(cartas)
            decision = "H"

            if tipo == "pair":
                decision = PAIR_STRATEGY.get(valor, {}).get(up, "H")
                print(f"👉 Tienes un par de {valor}.")
            elif tipo == "soft":
                decision = SOFT_STRATEGY.get(valor, {}).get(up, "H")
                print(f"👉 Tienes una mano suave de {valor + 11} (As + {valor - 10}).")
            else:
                decision = HARD_STRATEGY.get(valor, {}).get(up, "H")
                print(f"👉 Tienes una mano dura de {valor}.")

            consejos = {
                'H': 'Pedir (Hit)',
                'S': 'Plantarte (Stand)',
                'D': 'Doblar (Double) si puedes, si no: Pedir',
                'P': 'Separar (Split)',
            }

            print(f"✅ Recomendación: {consejos.get(decision, 'Pedir')}")

        except Exception as e:
            print("❌ Error: entrada no válida. Intenta de nuevo.")

        if input("\n¿Otra mano? (s/n): ").lower() != 's':
            print("👋 ¡Gracias por usar el simulador!")
            break

if __name__ == "__main__":
    main()