from json import dumps


def csv_to_records(text: str) -> list[dict]:
    if not text:
        return []

    lines = [line for line in text.split('\n') if line.strip()]
    if not lines:
        return []

    titles = [title.strip() for title in lines[0].split(',')]
    len_titles = len(titles)
    res = list()

    for line in lines[1:]:
        line = line.split(',')
        if not line:
            continue

        values = [value.strip() for value in line]
        if len(values) < len_titles:
            values += [''] * (len_titles - len(values))
        elif len(values) > len_titles:
            values = values[:len_titles]

        my_dict = dict()
        for i in range(len_titles):
            my_dict[titles[i]] = values[i]

        res.append(my_dict)

    return res


def auto_to_type(value: str):
    if value.lower() in ('true', 'yes'):
        return True
    if value.lower() == ('false', 'no'):
        return False

    try:
        return int(value)
    except ValueError:
        pass

    try:
        return float(value.replace(',', '.'))
    except ValueError:
        pass

    return value


def parse_settings(lines: list[str]) -> dict:
    if not lines:
        return dict()

    res = dict()
    f = 0

    for line in lines:
        line = line.strip()

        if not line:
            continue

        if line[0] == '#':
            continue

        line = line.split('#')[0].strip()

        if line == 'columns:':
            columns = []
            f = 1

        if f and line[0] == '-':
            columns.append(auto_to_type(line[1:].strip()))
            continue

        key, value = [i.strip() for i in line.split(':')]
        print(key, value)
        res[key] = auto_to_type(value)

    try:
        res['columns'] = columns
    except:
        pass
    
    return res
print(parse_settings(["# отчёт", "title: Отчёт за март", "decimals: 3,5", "active: true",
                "columns:", "  - город", "  - цена"]))
# {"title": "Отчёт за март", "decimals": 1, "active": True, "columns": ["город", "цена"]}

def merge_by_key(rows: list[dict], extra: dict, key: str = id) -> list[dict]:
        res = []
        for record in rows:
            _record = record.copy()

            key_value = record.get(key)

            if key_value in extra:
                data = extra[key_value]
                for key, value in data.items():
                    if key not in _record:
                        _record[key] = value

            res.append(_record)
        return res


def records_to_json(records: list[dict]) -> str:
    return dumps(records, ensure_ascii=False, indent=2, sort_keys=True)