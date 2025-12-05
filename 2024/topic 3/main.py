

def f1(data: str):
    print("Задача 1.");
    print(f"Вводные данные:\n{data}");
    input_data: list[str] = data.split(" ");
    odd: int = 0;
    even: int = 0;
    for i in input_data:
        if int(i) % 2 == 0:
            odd += 1;
        else:
            even += 1;
    return print(f"Ответ:\nЧётные: {odd}, Нечётные: {even}");

def f2(data: str, expected_string: str):
    print("Задача 2.");
    print(f"Вводные данные:\n{data}, Строка {expected_string}");
    input_data: list[str] = data.split(" ");
    for index, val in enumerate(input_data):
        if val == expected_string:
            print(f"Элемент '{expected_string}' найден на позиции {index}")
            return
    print("Элемент отсутствует.");

def f3(input_data: str, number: str):
    print("Задача 3.");
    print(f"Вводные данные:\n{input_data}, X = {number}");
    input_data.replace(number, " ");
    print(f"Ответ:\n{input_data}");

def f4(data: str):
    print("Задача 4.");
    print(f"Вводные данные:\n{data}");
    input_data: list[str] = data.split(" ");
    result: list = list();
    for i in input_data:
        if i not in result:
            result.append(i)
    print(f"Ответ:\n{" ".join(result)}");

def f5(data: str, shift: int):
    print("Задача 5.");
    print(f"Вводные данные:\n{data}, k = {shift}");
    input_data: list[str] = data.split(" ");
    result = input_data[shift:] + input_data[:shift];
    print(f"Ответ:\n{" ".join(result)}");

def f6(data: str):
    print("Задача 6.");
    print(f"Вводные данные:\n{data}");
    input_data: list[str] = data.split(" ");
    # result = sum([int(i) for i in input_data[::2]])
    result: int = 0;
    for i in input_data[1::2]:
        result += int(i);
    print(f"Ответ:\n{result}");


def main():
    input_data_file_name = "input_data.txt";
    with open(input_data_file_name, mode = 'r') as file:
        f1(file.readline().strip());
        f2(file.readline().strip().strip(), file.readline().strip());
        f3(file.readline().strip(), file.readline().strip());
        f4(file.readline().strip());
        f5(file.readline().strip(), int(file.readline().strip()));
        f6(file.readline().strip());
    

if __name__ == "__main__":
    main()