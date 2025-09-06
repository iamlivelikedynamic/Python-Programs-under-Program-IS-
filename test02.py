def form_triangle(num1, num2, num3):
    if (num1 + num2 > num3) and (num1 + num3 > num2) and (num2 + num3 > num1):
        return "Triangle can be formed"
    else:
        return "Triangle can't be formed"

# form_triangle(2,5,4)