

def f1():
    input_file_name: str = "document.txt";
    output_file_name: str = "document_updated.txt";
    keyword: str = "дождь";
    replacement: str = "ливень";
    result_strings: list[str] = list();
    counter_keywords: int = 0;
    counter_replacements: int = 0;

    with open(input_file_name, mode = 'r') as file:
        input_data: list[str] = file.readlines();
        for i in input_data:
            counter_keywords += i.lower().count(keyword);
            counter_replacements += i.count(keyword);
            result_strings.append(i.replace(keyword, replacement));
    
    with open(output_file_name, mode = 'w+') as file:
        file.writelines(result_strings);

    print(f"Количество слов {keyword} без учёта регистра: {counter_keywords}");
    print(f"Количество замен слова {keyword} на {replacement}: {counter_replacements}");


def f2():
    output_file_name: str = "report.txt";
    median_score: int = 0;
    total_score: int = 0;

    with open("students.txt", mode = 'r') as file:
        students = file.readlines();
    with open("scores.txt", mode = 'r') as file:
        scores = file.readlines();
    
    structured_scores: dict[str, int] = dict();
    for score in scores:
        structured_score = score.strip().split(", ");
        total_score += int(structured_score[1]);
        structured_scores[structured_score[0]] = int(structured_score[1]);
    scores_length = len(structured_scores);

    result_data: dict[str, int] = dict();
    for student in students:
        result_data[student.strip()] = structured_scores[student.strip()];
    
    median_score = total_score // scores_length;

    with open(output_file_name, mode = 'w+') as file:
        for key, value in result_data.items():
            file.write(f"{key}: {value} баллов\n");
        file.write(f"Средний балл: {median_score} баллов");


def main():
    f1()
    f2()


if __name__ == "__main__":
    main()