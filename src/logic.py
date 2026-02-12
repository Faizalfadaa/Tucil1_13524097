import time

def read_files():
    file_name = input("Masukkan Nama File: ")
    file_path = f'Tucil1_13524097/test/{file_name}'
    m = []
    with open(file_path, 'r') as file:
        for line in file:
            line = line.rstrip('\n\r')
            l = []
            for char in line:
                l.append(char)
            m.append(l)

    return m

def get_coordinates(m):
    coordinate_list = {}
    row_size = len(m)
    col_size = len(m)
    for i in range(row_size):
        for j in range(col_size):
            if m[i][j] in coordinate_list:
                coordinate_list[m[i][j]].append((i,j))
            else:
                coordinate_list[m[i][j]] = [(i,j)]

    return coordinate_list

def print_matrix(m):
    for i in range(len(m)):
        for j in range(len(m)):
            print(m[i][j], end='')
        print()

def is_list_coordinates_valid(m):
    x_coordinates = []
    y_coordinates = []

    condition = True
    for i in range(len(m)):
        if m[i][0] not in x_coordinates and m[i][1] not in y_coordinates:
            x_coordinates.append(m[i][0])
            y_coordinates.append(m[i][1])
        else:
            condition = False

    # check corners
    for i in range(len(m)):
        for j in range(len(m)):
            if (m[j][0] + 1 == m[i][0] and m[j][1] + 1 == m[i][1]) or (m[j][0] - 1 == m[i][0] and m[j][1] + 1 == m[i][1]) or (m[j][0] + 1 == m[i][0] and m[j][1] - 1 == m[i][1]) or (m[j][0] - 1 == m[i][0] and m[j][1] - 1 == m[i][1]):
                condition = False
    
    if condition == True:
        return True
    else:
        return False
    
def game_logic(m):
    start_time = time.perf_counter()
    color_list = get_coordinates(m)
    # print(color_list)
    coordinate_list = []

    # Get All of the index
    for color, coordinates in color_list.items():
        coordinate_list.append(coordinates)

    # Get the number of coordinates in all of the color
    # Initialize index for iteration
    number_of_color = []
    index_for_iteration = []
    for i in range(len(coordinate_list)):
        number_of_color.append(len(coordinate_list[i]) - 1)
        index_for_iteration.append(0)

    result = []
    idx_iteration = 0
    found = False
    case_count = 0
    while(found == False):
        # print(idx_iteration, coordinate_list[idx_iteration][index_for_iteration[idx_iteration]], [index_for_iteration[idx_iteration]])
        result.append(coordinate_list[idx_iteration][index_for_iteration[idx_iteration]])
        if is_list_coordinates_valid(result) == True:
            if len(result) == len(number_of_color):
                found = True
                break
            idx_iteration += 1
        else:
            result.pop()
            index_for_iteration[idx_iteration] += 1
            while(True):
                if index_for_iteration[idx_iteration] > number_of_color[idx_iteration]:
                    if result:
                        result.pop()
                    
                    if idx_iteration == 0:
                        found = True
                        break
                    else:
                        index_for_iteration[idx_iteration] = 0
                        idx_iteration -= 1
                        index_for_iteration[idx_iteration] += 1
                    # print(idx_iteration, index_for_iteration[idx_iteration], number_of_color[idx_iteration], result)
                else:
                    break
            
            # print(idx_iteration, index_for_iteration[idx_iteration], number_of_color[idx_iteration])
        # print(result)
        case_count += 1

    final_result = m        
    if found == True and result:
        for i in range(len(result)):
            final_result[result[i][0]][result[i][1]] = '#'
        
        print_matrix(final_result)
    else:
        print("No Answer")
   
    stop_time = time.perf_counter()
    time_taken = (stop_time - start_time) * 1000
    print(f"Waktu pencarian: {time_taken} ms")
    print(f"Banyak Kasus yang ditinjau: {case_count}")

    # for color, coordinate in coordinate_list.items():
    #     color_list.append(coordinate)
    # result = [[]]
    # final_result  = []
    # found  = False
    # for coordinates in color_list:
    #     temp = []
    #     for res in result:
    #         for coordinate in coordinates:
    #             temp.append(res + [coordinate])
    #     result = temp
    #     for res in result:
    #         if is_list_coordinates_valid(res) == True and len(res) == len(coordinate_list):
    #             found = True
    #             final_result = res
    #             break
    # 
    # if found == True:
    #     print(final_result)
    # else:
    #     print("No Answer")
        
# Run the code
m = read_files()
game_logic(m)