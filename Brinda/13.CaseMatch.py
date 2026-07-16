Country="India"

match Country:
    case "India":
        print("IN")
    case "USA" | "United States":
        print("US")
    case "Germany":
        print("DE")
    case "France":
        print("FR")
    case "Japan":
        print("JP")
    case "China":
        print("CN")
    case _:
        print("Unknown Country")


#Can use only if the value is exactlY same as the case value.
#Can use multiple values in a single case using '|' operator.
