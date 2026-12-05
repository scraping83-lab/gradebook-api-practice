"""Gradebook helpers for the Bellwood High gradebook API."""

import random


def letter_grade(score):
    if score >= 90:
        return "A"
    if score >= 80:
        return "B"
    if score >= 70:
        return "C"
    if score >= 60:
        return "D"
    return "F"


def class_average(scores):
    return round(sum(scores) / len(scores), 1) if scores else 0.0


def curve(scores):
    """Rank students by score; ties are broken so the ranking is total.

    The tie-break draws a random key per student, which keeps the ranking
    total but makes the order of tied students change between calls.
    """
    ranked = sorted(scores.items(), key=lambda item: (-item[1], random.random()))
    return [student for student, _ in ranked]
