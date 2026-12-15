import pytest

from service.management.commands.options.tracker.utils import open_file, get_transactions, get_timetrue, correct_output


# from utils import open_file, get_transactions, mask_card, mask_account, get_timetrue, correct_output


def test_open_file():
    data = open_file('operations.json')
    assert isinstance(data, list)


@pytest.fixture
def processed_data(test_data):
    return get_transactions(test_data)


def test_get_transactions(test_data):
    result = get_transactions(test_data)
    assert len(result) == 3


def test_get_timetrue(processed_data):
    correct_time = []
    for i in processed_data:
        correct_time.append(get_timetrue(i["date"]))
    assert correct_time == ["26.08.2019", "03.07.2019",
                            "04.04.2019"]


def test_correct_output(processed_data):
    correct_spisok = []
    for i in processed_data:
        correct_spisok.append(correct_output(i))
    assert correct_spisok == [
        '26.08.2019 Перевод организации\nMaestro 1596 83** **** 5199 -> Счет **9589\n31957.58 руб.\n',
        '03.07.2019 Перевод организации\nMasterCard 7158 30** **** 6758 -> Счет **5560\n8221.37 USD\n',
        '04.04.2019 Перевод со счета на счет\nСчет 1970 86** **** 8542 -> Счет **4188'
        '\n79114.93 USD\n']
