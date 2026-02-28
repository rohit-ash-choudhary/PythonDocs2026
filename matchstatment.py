def functionerr(status):
    match status:
        case 405:
            return "forbudden access"
        case 500:
            return "Interval server error"
        case 200:
           return "ok"
        case 401 | 403 | 404:
            return "now allowed"
        case _:
            return None


status=int(input("ente the status"))
print(functionerr(status))
