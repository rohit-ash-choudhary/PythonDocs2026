from enum import Enum
class Status(Enum):
    Success=200
    Error=500
    Not_Found=400

status_input = input("Enter status: ")
status = Status[status_input]


def webrequest(status):
    match status:
        case Status.Success:
            return 200
        case Status.Error:
            return 500
        case Status.Not_Found:
            return 400
        case _:
            return None


print(webrequest(status))
