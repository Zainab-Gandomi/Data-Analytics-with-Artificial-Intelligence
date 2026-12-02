
# write your code here
# Part 1: Build the base game character
class GameCharacter:
    starting_item = ["position", "torch", "bread"]   # Class attributes
    
    def __init__(self,name, health ):
        self.name = name                             # Inastance attributes
        self.health = health                         # Inastance attributes
        self.level = 1                               # Inastance attributes
    
    
    def introduce(self):
        return f"{self.name} is level {self.level} with {self.health} health."
        
    def show_inventory(self):
        return f"{self.name}'s starting items: {','.join(self.starting_item)}"
        
#game_character = GameCharacter("Thorin", "100")  
#print(game_character.introduce())
#print(game_character.show_inventory())

# Part 2: Build the Warrior subclass
class Warrior(GameCharacter):
    def __init__(self,name, health, weapon):
        super().__init__(name, health)
        self.weapon = weapon
        
    def special_move(self, target):
        damage = 20
        target.health -= damage
        return f"{self.name} lets out a battle cry and slashes {target.name} with their battle {self.weapon}, dealing {damage} damage!"
        

#warrior = Warrior("Thorin", 100, "axe")
#target_name = GameCharacter("Goblin", 50)

#print(warrior.special_move(target_name))

# Part 3: Playing the game

warrior = Warrior("Thorin", 100, "axe")
game_character = GameCharacter("Goblin",50)

print(warrior.introduce())
print(warrior.show_inventory())
print(game_character.introduce())
print(game_character.show_inventory())
print(warrior.special_move(game_character))
print(game_character.introduce())

