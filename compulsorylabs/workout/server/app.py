from flask import Flask, request, jsonify
from flask_migrate import Migrate
from models import db, Workout, Exercise, WorkoutExercise
from schemas import *

app = Flask(__name__)
app.config['SQLALCHEMY_DATABASE_URI'] = 'sqlite:///app.db'
app.config['SQLALCHEMY_TRACK_MODIFICATIONS'] = False

db.init_app(app)
migrate = Migrate(app, db)

# ---------------- WORKOUT ROUTES ----------------

@app.route('/workouts', methods=['GET'])
def get_workouts():
    workouts = Workout.query.all()
    return jsonify(WorkoutSchema(many=True).dump(workouts))

@app.route('/workouts/<int:id>', methods=['GET'])
def get_workout(id):
    workout = Workout.query.get(id)
    if not workout:
        return {"error": "Not found"}, 404
    return WorkoutSchema().dump(workout)

@app.route('/workouts', methods=['POST'])
def create_workout():
    data = request.get_json()
    try:
        validated = WorkoutSchema().load(data)
        workout = Workout(**validated)
        db.session.add(workout)
        db.session.commit()
        return WorkoutSchema().dump(workout), 201
    except Exception as e:
        return {"error": str(e)}, 400

@app.route('/workouts/<int:id>', methods=['DELETE'])
def delete_workout(id):
    workout = Workout.query.get(id)
    if not workout:
        return {"error": "Not found"}, 404
    db.session.delete(workout)
    db.session.commit()
    return {"message": "Deleted"}

# ---------------- EXERCISE ROUTES ----------------

@app.route('/exercises', methods=['GET'])
def get_exercises():
    exercises = Exercise.query.all()
    return jsonify(ExerciseSchema(many=True).dump(exercises))

@app.route('/exercises/<int:id>', methods=['GET'])
def get_exercise(id):
    exercise = Exercise.query.get(id)
    if not exercise:
        return {"error": "Not found"}, 404
    return ExerciseSchema().dump(exercise)

@app.route('/exercises', methods=['POST'])
def create_exercise():
    data = request.get_json()
    try:
        validated = ExerciseSchema().load(data)
        exercise = Exercise(**validated)
        db.session.add(exercise)
        db.session.commit()
        return ExerciseSchema().dump(exercise), 201
    except Exception as e:
        return {"error": str(e)}, 400

@app.route('/exercises/<int:id>', methods=['DELETE'])
def delete_exercise(id):
    exercise = Exercise.query.get(id)
    if not exercise:
        return {"error": "Not found"}, 404
    db.session.delete(exercise)
    db.session.commit()
    return {"message": "Deleted"}

# ---------------- ADD EXERCISE TO WORKOUT ----------------

@app.route('/workouts/<int:workout_id>/exercises/<int:exercise_id>/workout_exercises', methods=['POST'])
def add_exercise_to_workout(workout_id, exercise_id):
    data = request.get_json()

    workout_ex = WorkoutExercise(
        workout_id=workout_id,
        exercise_id=exercise_id,
        reps=data.get("reps"),
        sets=data.get("sets"),
        duration_seconds=data.get("duration_seconds")
    )

    db.session.add(workout_ex)
    db.session.commit()

    return {"message": "Exercise added"}, 201


if __name__ == '__main__':
    app.run(port=5555, debug=True)