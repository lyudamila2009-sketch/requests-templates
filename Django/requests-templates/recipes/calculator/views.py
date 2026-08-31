from django.shortcuts import render

DATA = {
    'omlet': {
        'яйца, шт': 2,
        'молоко, л': 0.1,
        'соль, ч.л.': 0.5,
    },
    'pasta': {
        'макароны, г': 0.3,
        'сыр, г': 0.05,
    },
    'buter': {
        'хлеб, ломтик': 1,
        'колбаса, ломтик': 1,
        'сыр, ломтик': 1,
        'помидор, ломтик': 1,
    },
    # можете добавить свои рецепты ;)
}

# for key, value in person.items():
#     print(f"Key: {key}, Value: {value}")
def get_recipe_context(recipe_name):
    """Возвращает context с рецептом из DATA."""
    #return {'recipe': DATA.get(recipe_name, {})}
    base_recipe = DATA.get(recipe_name, {})
    return base_recipe


def omlet(request, servings):
    #base_recipe = DATA.get('omlet', {})
    base_recipe = get_recipe_context('omlet')
    recipe = {ingredient: amount * servings for ingredient, amount in base_recipe.items()}
    context = {'recipe': recipe}
    return render(request, 'calculator/index.html', context)


def pasta(request, servings):
    base_recipe = DATA.get('pasta', {})
    recipe = {ingredient: amount * servings for ingredient, amount in base_recipe.items()}
    context = {'recipe': recipe}
    return render(request, 'calculator/index.html', context)


def buter(request, servings):
    base_recipe = DATA.get('buter', {})
    recipe = {ingredient: amount * servings for ingredient, amount in base_recipe.items()}
    context = {'recipe': recipe}
    return render(request, 'calculator/index.html', context)
