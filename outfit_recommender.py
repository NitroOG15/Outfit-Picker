#!/usr/bin/env python3
# outfit_recommender.py - Simple Outfit Recommender

def get_outfit(weather, occasion):
    weather = weather.lower()
    occasion = occasion.lower()

    if weather == "sunny":
        if occasion == "casual":
            return "T-shirt, shorts, and sneakers."
        elif occasion == "formal":
            return "Light blazer, shirt, and chinos."
        else:
            return "Comfortable cotton wear."
    elif weather == "rainy":
        if occasion == "casual":
            return "Waterproof jacket, jeans, and boots."
        elif occasion == "formal":
            return "Dark suit with an umbrella."
        else:
            return "Raincoat and slip-proof shoes."
    elif weather == "cold":
        if occasion == "casual":
            return "Sweater, jeans, and warm shoes."
        elif occasion == "formal":
            return "Overcoat, shirt, and formal trousers."
        else:
            return "Layered warm clothes with gloves."
    else:
        return "Unable to determine outfit. Please check input."

def main():
    print("👕 Outfit Recommender 👖")
    weather = input("Enter weather (sunny/rainy/cold): ")
    occasion = input("Enter occasion (casual/formal/other): ")
    suggestion = get_outfit(weather, occasion)
    print("\nRecommended Outfit: ", suggestion)

if __name__ == "__main__":
    main()
