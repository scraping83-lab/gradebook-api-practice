from gradebook import letter_grade, class_average, curve


def test_letter_grade_boundaries():
    assert letter_grade(90) == "A"
    assert letter_grade(89) == "B"
    assert letter_grade(60) == "D"
    assert letter_grade(59) == "F"


def test_class_average_rounds_to_one_decimal():
    assert class_average([80, 90, 85]) == 85.0
    assert class_average([]) == 0.0


def test_curve_orders_by_score():
    scores = {"Ada": 91, "Linus": 78, "Grace": 85}
    assert curve(scores) == ["Ada", "Grace", "Linus"]


def test_curve_handles_ties():
    scores = {"Ada": 85, "Linus": 78, "Grace": 85}
    assert curve(scores) == ["Ada", "Grace", "Linus"]
