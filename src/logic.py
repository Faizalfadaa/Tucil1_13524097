import time

class GameLogic:
    def __init__(self, render, delay_next_iteration, show_final_page):
        self.coordinate_list = []
        self.color_list = []
        self.number_of_color = []
        self.index_for_iteration = []

        self.result = []
        self.idx_iteration = 0
        self.found = False
        self.case_count = 0

        self.time_taken = 0
        self.text_output = ""

        self.final_result = []

        self.render = render
        self.delay_next_iteration = delay_next_iteration
        self.show_final_page = show_final_page

    def get_coordinates(self, m):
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

    def print_matrix(self, m):
        for i in range(len(m)):
            for j in range(len(m)):
                print(m[i][j], end='')
            print()

    def is_list_coordinates_valid(self, m):
        x_coordinates = []
        y_coordinates = []

        condition = True
        for i in range(len(m)):
            if m[i][0] not in x_coordinates and m[i][1] not in y_coordinates:
                x_coordinates.append(m[i][0])
                y_coordinates.append(m[i][1])
            else:
                condition = False

        # Check corners
        for i in range(len(m)):
            for j in range(len(m)):
                if ((m[j][0] + 1 == m[i][0] and m[j][1] + 1 == m[i][1]) 
                    or (m[j][0] - 1 == m[i][0] and m[j][1] + 1 == m[i][1]) 
                    or (m[j][0] + 1 == m[i][0] and m[j][1] - 1 == m[i][1]) 
                    or (m[j][0] - 1 == m[i][0] and m[j][1] - 1 == m[i][1])):
                    condition = False

        if condition == True:
            return True
        else:
            return False
    
    def game_logic(self, m):
        start_time = time.perf_counter()
        self.color_list = self.get_coordinates(m)
        self.coordinate_list = []

        # Get All of the index
        for _, coordinates in self.color_list.items():
            self.coordinate_list.append(coordinates)

        # Get the number of coordinates in all of the color
        # Initialize index for iteration
        for i in range(len(self.coordinate_list)):
            self.number_of_color.append(len(self.coordinate_list[i]) - 1)
            self.index_for_iteration.append(0)

        snapshots = []
        print("Searching for answers ... (wait)")
        while(self.found == False):
            self.result.append(self.coordinate_list[self.idx_iteration][self.index_for_iteration[self.idx_iteration]])
            if self.is_list_coordinates_valid(self.result) == True:
                if len(self.result) == len(self.number_of_color):
                    self.found = True
                    snapshots.append(self.result[:])
                    self.render(snapshots)
                    break
                self.idx_iteration += 1
            else:
                self.result.pop()
                self.index_for_iteration[self.idx_iteration] += 1
                while(True):
                    if self.index_for_iteration[self.idx_iteration] > self.number_of_color[self.idx_iteration]:
                        if self.result:
                            self.result.pop()

                        if self.idx_iteration == 0:
                            self.found = True
                            self.render(snapshots)
                            break
                        else:
                            self.index_for_iteration[self.idx_iteration] = 0
                            self.idx_iteration -= 1
                            self.index_for_iteration[self.idx_iteration] += 1
                    else:
                        break
            self.case_count += 1
            snapshots.append(self.result[:])

            if len(snapshots) == 25:
                self.render(snapshots)
                snapshots = []
                self.delay_next_iteration(100)

        self.final_result = m        
        if self.found == True and self.result:
            for i in range(len(self.result)):
                self.final_result[self.result[i][0]][self.result[i][1]] = '#'

            self.print_matrix(self.final_result)
        else:
            print("No Answer")

        matrix_output = ""
        for i in range(len(self.final_result)):
            line = ""
            for j in range(len(self.final_result)):
                line += self.final_result[i][j]
            matrix_output += line
            matrix_output += "\n" 

        stop_time = time.perf_counter()
        self.time_taken = (stop_time - start_time) * 1000
        self.text_output = f"{matrix_output}\nWaktu pencarian: {self.time_taken: .2f} ms\nBanyak kasus yang ditinjau: {self.case_count}"

        print(f"Waktu pencarian: {self.time_taken:.2f} ms")
        print(f"Banyak Kasus yang ditinjau: {self.case_count}")

        self.delay_next_iteration(1000)
        self.show_final_page()