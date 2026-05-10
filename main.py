# 01-python_basics__workshop__task04_number-guessing-game-3
#
from random import randint
import re
#
# constants
TYPES_OF_DIE=["D3", "D4", "D6", "D8", "D10", "D12", "D20", "D100"]
#
def err(msg: str ="") -> int:
    if msg=="":
        print(f"error")
    else:
        print(f"error: {msg}")
    return 0

def dice(roll: str ="D6", types_of_die: list = ["D6"]) -> int:
    # formula: xDy+z
    #
    # roll: replace string "roll" and " "
    roll=roll.replace("roll", "").replace(" ","").upper()
    #
    # roll: dekompozitions ...
    try:
        match_roll = re.fullmatch(r"(?:(\d+))?(D\d+)([+-]\d+)?", roll)
        if match_roll:
            x       = int(match_roll.group(1)) if match_roll.group(1) else 1
            d_type  = str(match_roll.group(2))
            z       = int(match_roll.group(3)) if match_roll.group(3) else 0
            # print(f" * x = {x} | d_type = {d_type} | z = {z}")
        else:
            err("Parameter roll=\""+roll+"\" could not be decomposed!")
            return -1
    except ValueError:
        err("Parameter roll=\"" + roll + "\" have wrong format!")
        return -1
    # type of Die [Dy]
    if d_type in types_of_die:
       d_max = int(d_type[1:])
    else:
        err("The type of Die \""+d_type+"\" is unknown!")
        return -1
    #
    # check value: xDy(max)-z => 0
    if ((d_max*x)+z) < 0:
        err(f"Even though you roll the dice {d_type} {x} times the highest possible value, after subtracting the value {z} you get a negative number!")
        return -1
    #
    # random values
    d_rolls=0
    for i in range(x):
        rand = randint(1, d_max)
        d_rolls += rand
        # print(f" * i = {i} | rand = {rand} | d_rolls = {d_rolls}")
    #
    # modifikator
    d_rolls = d_rolls + z
    if d_rolls < 0:
        err(f"The result of your roll {roll} is a negative number!")
        return -1
    return d_rolls


# main - start
game="roll 2d10-10"
return_value=dice(game,TYPES_OF_DIE)
print(f"roll: {game} --- return value: {return_value}")
# main - end
