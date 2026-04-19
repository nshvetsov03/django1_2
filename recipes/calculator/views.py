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
}


def recipe_detail(request, recipe_name):
    recipe = DATA.get(recipe_name, {})

    servings = request.GET.get('servings', 1)
    try:
        servings = int(servings)
        if servings < 1:
            servings = 1
    except (ValueError, TypeError):
        servings = 1

    scaled_recipe = {}
    for ingredient, amount in recipe.items():
        scaled_recipe[ingredient] = amount * servings

    context = {
        'recipe': scaled_recipe
    }

    return render(request, 'calculator/index.html', context)