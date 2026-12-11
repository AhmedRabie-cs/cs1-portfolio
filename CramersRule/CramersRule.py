#CramersRule


def det3(matrix):
    det = (matrix[0][0] * ((matrix[1][1] * matrix[2][2]) - (matrix[1][2] * matrix[2][1]))
    - matrix[0][1] * (matrix[1][0] * matrix[2][2] - matrix[1][2] * matrix[2][0])
    + matrix[0][2] * (matrix[1][0] * matrix[2][1] - matrix[1][1] * matrix[2][0]))
    return det





#MAIN

print("This program uses Cramer's Rule to solve a linear system.")
print("Enter each of 3 linear equations as four integers seperated by space.")
print("For example, x - 2y + 3z = 4 should be entered as 1 -2 3 4")

equation11, equation12, equation13, equation14, = input("Enter equation 1: ").split()
equation21, equation22, equation23, equation24, = input("Enter equation 2: ").split()
equation31, equation32, equation33, equation34, = input("Enter equation 3: ").split()


equation11 = float(equation11)
equation12 = float(equation12)
equation13 = float(equation13)
equation14 = float(equation14)


equation1 = [equation11, equation12, equation13, equation14]

equation21 = float(equation21)
equation22 = float(equation22)
equation23 = float(equation23)
equation24 = float(equation24)


equation2 = [equation21, equation22, equation23, equation24]

equation31 = float(equation31)
equation32 = float(equation32)
equation33 = float(equation33)
equation34 = float(equation34)


equation3 = [equation31, equation32, equation33, equation34]


coef_matrix = [
    [equation1[0], equation1[1], equation1[2]],
    [equation2[0], equation2[1], equation2[2]],
    [equation3[0], equation3[1], equation3[2]]
    ]

constant = [
    equation1[3],
    equation2[3],
    equation3[3]
    
    ]

detA = det3(coef_matrix)

if detA != 0:
    
    matrix_x = [
        [constant[0], coef_matrix[0][1], coef_matrix[0][2]],
        [constant[1], coef_matrix[1][1], coef_matrix[1][2]],
        [constant[2], coef_matrix[2][1], coef_matrix[2][2]]
        ]
    
    matrix_y = [
        [coef_matrix[0][0],constant[0] , coef_matrix[0][2]],
        [coef_matrix[1][0], constant[1], coef_matrix[1][2]],
        [coef_matrix[2][0], constant[2], coef_matrix[2][2]]
        ]
    
    matrix_z = [
        [coef_matrix[0][0],coef_matrix[0][1] ,constant[0]],
        [coef_matrix[1][0], coef_matrix[1][1], constant[1]],
        [coef_matrix[2][0], coef_matrix[2][1],constant[2]]
        ]
    
    x = det3(matrix_x) / detA
    y = det3(matrix_y) / detA
    z = det3(matrix_z) / detA
    
    print(f"The system has unique solution ({x}, {y}, {z})")
    
else:
    print("The system does not have a unique solution because the determinant is 0")