def optimal_zinc( nums: list[int], target: int ):
    zinc_map = {}

    for i, num in enumerate (nums):
        complement = target - num
        if complement in zinc_map:
            return [i, zinc_map[complement]]
           

                
        zinc_map[num] = i

    return False

# The Driver Code (Tests the function)
foods = [2, 7, 11, 15]
target_zinc = 9

# Call the function (No 'self' needed here)
result = optimal_zinc(foods, target_zinc)

print(f"Optimal Foods Found at indices: {result}")

class BioTracker:
    def __init__(self, target_zinc):
        self.target_zinc = target_zinc
        self.daily_log = []
    
    def add_food(self, zinc_amount):
        self.daily_log.append(zinc_amount)
        print(f"Logged food with {zinc_amount} mg of zinc")
    
    def find_optimal_combo(self):
        zinc_map = {}
        
        for i, num in enumerate(self.daily_log):
            complement = self.target_zinc - num
            if complement in zinc_map:
                return [zinc_map[complement], i]
            
            zinc_map[num] = i
            
        return "No optimal combo found."


my_tracker = BioTracker(target_zinc=25)

my_tracker.add_food(10)
my_tracker.add_food(5)
my_tracker.add_food(15)

result = my_tracker.find_optimal_combo()
print(f"Optimal Combo Indices: {result}")