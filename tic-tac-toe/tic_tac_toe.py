def main():
    print("Tic-Tac-Toe")

    first_person = ""

    while (first_person != "X") and (first_person != "O"):
        first_person = input("Is the first person O or X: ").strip().capitalize()

    positions = {
        "1-1": " ",
        "1-2": " ",
        "1-3": " ",
        "2-1": " ",
        "2-2": " ",
        "2-3": " ",
        "3-1": " ",
        "3-2": " ",
        "3-3": " ",
    }

    if first_person == "X":
        second_person = "O"
    else:
        second_person = "X"

    numbers = [1, 2, 3]

    while " " in positions.values():
        first_person_row = 0
        first_person_column = 0

        while first_person_row not in numbers or first_person_column not in numbers:
            first_person_position = input(
                f"Enter where you want to place your '{first_person}' format:row-column "
            ).strip()
            try:
                first_person_row, first_person_column = map(
                    int, first_person_position.split("-")
                )
            except Exception as e:
                first_person_column = 0
                first_person_row = 0
            if positions.get(first_person_position) == " ":
                positions[first_person_position] = first_person
            else:
                first_person_row = 0
                first_person_column = 0
            positions, game_state = is_point(positions)

            print_board(positions, game_state)
        if game_state != "":
            break

        if " " in positions.values():
            second_person_row = 0
            second_person_column = 0

            while (
                second_person_row not in numbers or second_person_column not in numbers
            ):
                second_person_position = input(
                    f"Enter where you want to place your '{second_person}' format-row:column "
                ).strip()
                try:
                    second_person_row, second_person_column = map(
                        int, second_person_position.split("-")
                    )
                except Exception as e:
                    second_person_column = 0
                    second_person_row = 0
                if positions.get(second_person_position) == " ":
                    positions[second_person_position] = second_person
                else:
                    second_person_column = 0
                    second_person_row = 0
            positions, game_state = is_point(positions)

            print_board(positions, game_state)
        if game_state != "":
            break


def print_board(positions, game_state):
    for row in range(1, 4):
        print(f"{'|'.join([positions.get(f'{row}-{i}') for i in range(1, 4)])}")
        if row < 3:
            print("-+-+-")
    print(game_state)


def is_point(positions):
    for row in range(1, 4):
        row_content = [positions.get(f"{row}-{i}") for i in range(1, 4)]
        if row_content.count("X") == 3:
            for i in range(1, 4):
                positions[f"{row}-{i}"] = "Ӿ"
            return positions, "Winner is X"
        elif row_content.count("O") == 3:
            for i in range(1, 4):
                positions[f"{row}-{i}"] = "Ө"
            return positions, "Winner is O"
    for column in range(1, 4):
        column_content = [positions.get(f"{i}-{column}") for i in range(1, 4)]
        if column_content.count("X") == 3:
            for i in range(1, 4):
                positions[f"{i}-{column}"] = "Ӿ"
            return positions, "Winner is X"
        elif column_content.count("O") == 3:
            for i in range(1, 4):
                positions[f"{i}-{column}"] = "Ө"
            return positions, "Winner is O"
    principle_diagonal = [positions.get(f"{i}-{i}") for i in range(1, 4)]
    if principle_diagonal.count("X") == 3:
        for i in range(1, 4):
            positions[f"{i}-{i}"] = "Ӿ"
        return positions, "Winner is X"
    elif principle_diagonal.count("O") == 3:
        for i in range(1, 4):
            positions[f"{i}-{i}"] = "Ө"
        return positions, "Winner is O"
    non_principle_diagonal = [
        positions.get("1-3"),
        positions.get("2-2"),
        positions.get("3-1"),
    ]
    if non_principle_diagonal.count("X") == 3:
        for i in ["1-3", "2-2", "3-1"]:
            positions[i] = "Ӿ"
        return positions, "Winner is X"
    elif non_principle_diagonal.count("O") == 3:
        for i in ["1-3", "2-2", "3-1"]:
            positions[i] = "Ө"
        return positions, "Winner is O"

    return positions, ""


main()
