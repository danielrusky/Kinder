from utils import open_file, get_transactions, correct_output


def main():
    data = open_file('operations.json')

    data = get_transactions(data)
    for row in data:
        print(correct_output(row))


if __name__ == "__main__":
    main()

