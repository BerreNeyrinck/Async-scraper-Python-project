

def countdown(countdown_from):
    print(countdown_from)
    if(countdown_from == 0):
        return None
    else:
        countdown(countdown_from-1)


if __name__ == '__main__':
    countdown(10)