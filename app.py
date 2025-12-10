from flask import Flask,jsonify, render_template


app = Flask(__name__)

class BioTracker:
    def __init__(self, target_zinc):
        self.target_zinc = target_zinc
        self.daily_log = []
    
    def add_food(self, zinc_amount):
        self.daily_log.append(zinc_amount)

    def find_optimal_combo(self):
        zinc_map = {}
        for i, num in enumerate(self.daily_log):
            complement = self.target_zinc - num
            if complement in zinc_map:
                return [zinc_map[complement], i]
            zinc_map[num] = i
                
            zinc_map[num] = i
        return "No combo found"

@app.route('/analyze-zinc')
def run_analyze():
    tracker = BioTracker(target_zinc=25)

    tracker.add_food(10)
    tracker.add_food(5)
    tracker.add_food(15)


    result = tracker.find_optimal_combo()

    current_sleep = 8


    return render_template(
        'dashboard.html',
        target=25,
        indices=result,
        message="Hypertrophy Sequence Identified.",
        sleep_score=current_sleep
    )


if __name__ == '__main__':
    app.run(debug=True)