def is_draw(goals_for, goals_against):
        return goals_for == goals_against

print(is_draw(2, 2))   # should be True
print(is_draw(3, 1))   # should be False