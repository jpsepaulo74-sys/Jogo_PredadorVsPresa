class PredatorBehavior:
    """Minimal predator behavior used by tests: move one step toward prey."""
    def __init__(self):
        pass

    def step_toward(self, predator, prey):
        # move predator one cell closer (manhattan)
        if predator.cx < prey.cx:
            predator.cx += 1
        elif predator.cx > prey.cx:
            predator.cx -= 1
        elif predator.cy < prey.cy:
            predator.cy += 1
        elif predator.cy > prey.cy:
            predator.cy -= 1


class PreyBehavior:
    """Minimal prey behavior used by tests: move away from predator if adjacent."""
    def __init__(self):
        pass

    def flee(self, prey, predator, grid=None):
        # if predator is adjacent, move prey one cell away
        dx = prey.cx - predator.cx
        dy = prey.cy - predator.cy
        if abs(dx) + abs(dy) == 0:
            # same cell: try move right
            prey.cx += 1
        elif abs(dx) + abs(dy) == 1:
            if dx == 1:
                prey.cx += 1
            elif dx == -1:
                prey.cx -= 1
            elif dy == 1:
                prey.cy += 1
            elif dy == -1:
                prey.cy -= 1