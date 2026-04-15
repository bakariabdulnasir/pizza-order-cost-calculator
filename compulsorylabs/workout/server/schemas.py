from marshmallow import Schema, fields, validates, ValidationError

# ---------------- Exercise Schema ----------------
class ExerciseSchema(Schema):
    id = fields.Int(dump_only=True)
    name = fields.Str(required=True)
    category = fields.Str(required=True)
    equipment_needed = fields.Bool(required=True)

    # SCHEMA VALIDATION 1
    @validates('name')
    def validate_name(self, value):
        if len(value) < 2:
            raise ValidationError("Name too short")

    # SCHEMA VALIDATION 2
    @validates('category')
    def validate_category(self, value):
        if not value:
            raise ValidationError("Category required")


# ---------------- Workout Schema ----------------
class WorkoutSchema(Schema):
    id = fields.Int(dump_only=True)
    date = fields.Date(required=True)
    duration_minutes = fields.Int(required=True)
    notes = fields.Str()

    # SCHEMA VALIDATION 3
    @validates('duration_minutes')
    def validate_duration(self, value):
        if value <= 0:
            raise ValidationError("Must be > 0")


# ---------------- Join Schema ----------------
class WorkoutExerciseSchema(Schema):
    id = fields.Int(dump_only=True)
    workout_id = fields.Int(required=True)
    exercise_id = fields.Int(required=True)
    reps = fields.Int()
    sets = fields.Int()
    duration_seconds = fields.Int()