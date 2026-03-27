def log_action(func):
    def wrapper(*args, **kwargs):
        print(f"[ACTION] {func.__name__} executed")
        return func(*args, **kwargs)
    return wrapper
class Chef:
    _total_chefs = 0  
    def __init__(self, name, license_no):
        self.name = name
        self.license_no = license_no
        self._recipes = {}   
        Chef._total_chefs +=1
    @log_action
    def submit_recipe(self, recipe_name, rating):
        recipe_name = recipe_name.upper()
        self._recipes[recipe_name] = rating
        return f"{self.name} submitted {recipe_name} rated {rating}"
     def avg_rating(self):
        if len(self._recipes) == 0:
            return 0.0
        avg = sum(self._recipes.values) / len(self._recipes)
        return float(round(avg, 1))

    def best_recipe(self):
        if len(self._recipes) == 0:
            return "No recipes"
        return max(self._recipes, key=self._recipes.get)
    @classmethod
    def from_enrollment(cls, data):
        name, license_no = data.split("-")
        return cls(name, license_no)
    @staticmethod
    def is_valid_license(license_no):
        return len(license_no) == 7 and license_no.isdigit()
    @classmethod
    def total_chefs(cls):
        return cls._total_chefs
