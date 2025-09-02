import requests, json
from collections import deque


def meal_search():
    while True:
            search = input("Please enter Meal name ('back' to back to menu): ")
            pull_meal = search
            url = f"https://www.themealdb.com/api/json/v1/1/search.php?s={pull_meal}"

            if search.lower() == "back":
                 print("😊Thanks for using!")
                 break
            
            try:  
                response = requests.get(url, timeout=5)
                data = response.json()

                if data["meals"] is None:
                    print("❌Invalid meal name!")
                    continue
                
                meal = data["meals"][0]
                meal_name = meal["strMeal"]
                category = meal["strCategory"]
                area = meal["strArea"]
                
                ingredients = []
                for i in range(1, 21):
                    ingredient = meal.get(f"strIngredient{i}")
                    measure = meal.get(f"strMeasure{i}") or ""
                    if ingredient and ingredient.strip() != "":
                        ingredients.append(f"{measure.strip()} {ingredient.strip()}")
                instructions = meal["strInstructions"]

                print(f"\n🍽️ The searched meal is {meal_name}")
                print(f"📝 Category: {category}")
                print(f"🍴 Cusine: {area}")
                print(f"\n🥣Ingredients: ")
                for ing in ingredients:
                    print(f"   - {ing}")
                print(f"\n🧑🏻 Instructions: {instructions}")
                    
                choice = input("Press 'Enter' for next meal (or 'back' to back to menu): ").lower()
                if choice == "back":
                    break

            except requests.exceptions.RequestException as e:
                print(("⚠️ Network error:", e))
            except KeyError:
                print("⚠️ Couldn't read meal data. Please try again.")
            except Exception as e:
                print("⚠️ Something went wrong:", e)


def random_meal():
    while True:
        url = f"https://www.themealdb.com/api/json/v1/1/random.php"
        response = requests.get(url)
        data = response.json()
        meal = data["meals"][0]

        meal_name = meal["strMeal"]
        catergory = meal["strCategory"]
        area = meal["strArea"]
        ingredients = []
        for i in range(1, 21):
            ingredient = meal.get(f"strIngredient{i}")
            measure = meal.get(f"strMeasure{i}") or ""
            if ingredient and ingredient.strip() != "":
                ingredients.append(f"{measure.strip()} {ingredient.strip()}")
        instructions = meal["strInstructions"]


        print(f"\n🍽️ The random meal is {meal_name}")
        print(f"📝 Category: {catergory}")
        print(f"🍴 Cuisine: {area}")
        print(f"\n🥣Ingredients: ")
        for ing in ingredients:
            print(f"   - {ing}")
        print(f"\n🧑🏻 Instructions: {instructions}")
        
        choice = input("Press 'Enter' for next meal (or 'back' to return, 'save' to save): ").lower()
        if choice == "back":
            break

        elif choice == "save":
            saved_meals.append(meal)
            save_to_file()
            print(f"✅ {meal['strMeal']} saved!")
            s_choice = input("Press enter to continue or type 'back' to return: ")
            if s_choice != "back":
                continue
            else:
                return

def load_saved(filename = "saved_recipes.json"):
    try:
        with open(filename, "r") as f:
            return json.load(f)
    except FileNotFoundError:
        return []
    
def save_to_file(filename = "saved_recipes.json"):
    with open(filename, "w") as f:
        json.dump(list(saved_meals),f, indent=2)
    
saved_meals = deque(load_saved(), maxlen=50)

def saved():
    if not saved_meals:
        print("📂 No saved recipes yet!")
        return
    
    while True:
        print("\n📁 Your saved recipes: ")
        for idx, meal in enumerate(saved_meals, 1):
            print(f"{idx}. {meal['strMeal']} ({meal['strCategory']}, {meal['strArea']})")
        
        print("\nType the number to view details or 'back' to return")
        choice = input("➡️ ").lower()

        if choice == "back":
            return
        
        elif choice.isdigit():
            choice = int(choice)

            if 1 <= choice <= len(saved_meals):
                meal = saved_meals[choice - 1]
                meal_name = meal["strMeal"]
                category = meal["strCategory"]
                area = meal["strArea"]

                ingredients = []
                for i in range(1, 21):
                    ingredient = meal.get(f"strIngredient{i}")
                    measure = meal.get(f"strMeasure{i}")
                    if ingredient and ingredient.strip() != "":
                        ingredients.append(f"{measure.strip()} {ingredient.strip()}")
                
                instructions = meal["strInstructions"]

                print(f"\n🍽️ The saved meal is {meal_name}")
                print(f"📝 Category: {category}")
                print(f"🍴 Cuisine: {area}")
                print(f"\n🥣Ingredients: ")
                for ing in ingredients:
                    print(f"   - {ing}")
                print(f"\n🧑🏻 Instructions: {instructions}")

                input("\nPress Enter to return...")
            else:
                print("⚠️ Invalid number!")
        else:
            print("⚠️ Invalid number!")
        
def main():
    while True:
        print("=" * 40)        
        print("😊 The RealMealTaste App!")
        print("=" * 40)
        print("\n1. Search a Meal")
        print("2. Random Meal")
        print("3. Saved")
        print("4. Exit")
        choise = input("Your choise: ")

        if choise == "1":
            meal_search()
        
        elif choise == "2":
            random_meal()

        elif choise == "3":
            saved()
        
        elif choise == "4":
            print("⚠️ Thanks for using RealMealTaste!")
            break
        
        else:
            print("😊 Invalid choice, please choose 1-4.")

if __name__ == "__main__":
    main()