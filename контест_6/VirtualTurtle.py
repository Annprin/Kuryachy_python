def setting(direction):
    x = 0
    y = 0
    match (direction):
        case 0:
            x = 1
            y = 0
        case 1:
            x = 0
            y = 1
        case 2:
            x = -1
            y = 0
        case 3:
            x = 0
            y = -1
    return (x, y)

def turtle(coord, direction):
    xnow, ynow = coord
    val = yield
    x, y = setting(direction)
    while(True):
        match val:
            case 'f':
                xnow += x
                ynow += y
            case 'l':
                direction += 1
                direction %= 4
                x, y = setting(direction)
            case 'r':
                direction -= 1
                direction += 4
                direction %= 4
                x, y = setting(direction)
        val = yield (xnow, ynow)