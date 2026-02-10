# Monkey Banana Problem in Python

def move(state):
    pos, monkey, box, banana = state
    next_states = []

    # grasp
    if pos == "middle" and monkey == "onbox" and box == "middle" and banana == "hasnot":
        next_states.append(("middle", "onbox", "middle", "has"))

    # climb
    if monkey == "onfloor" and pos == box:
        next_states.append((pos, "onbox", box, banana))

    # drag box
    if monkey == "onfloor" and pos == box:
        for new_pos in ["atdoor", "middle", "atwindow"]:
            if new_pos != pos:
                next_states.append((new_pos, "onfloor", new_pos, banana))

    # walk
    if monkey == "onfloor":
        for new_pos in ["atdoor", "middle", "atwindow"]:
            if new_pos != pos:
                next_states.append((new_pos, "onfloor", box, banana))

    return next_states


def canget(state, visited=set()):
    if state[3] == "has":      # banana obtained
        return True

    if state in visited:
        return False

    visited.add(state)

    for next_state in move(state):
        if canget(next_state, visited):
            return True

    return False


# main
start_state = ("atdoor", "onfloor", "atwindow", "hasnot")

if canget(start_state):
    print("Yes, the monkey can get the banana!")
else:
    print("No, the monkey cannot get the banana.")
