"""Evaluate recorded predictions against human annotations, including missing data."""
import csv
import json
from collections import Counter
from itertools import combinations
from pathlib import Path

DIRECTORY = Path(__file__).resolve().parent
LABELS = ['coc_loc', 'ngoai_bai', 'bam_nut', 'dap_ngan', 'tu_hoi', 'hoi_sau', 'neu_y_rieng']
HUMANS = ['nhan_nguoi_1', 'nhan_nguoi_2', 'nhan_nguoi_3']

def load(path):
    with path.open(encoding='utf-8-sig', newline='') as stream:
        return list(csv.DictReader(stream))

def table(headers, rows):
    lines = ['| ' + ' | '.join(headers) + ' |', '|' + '---|' * len(headers)]
    lines.extend('| ' + ' | '.join(map(str, row)) + ' |' for row in rows)
    return '\n'.join(lines)

def agreement(left, right):
    shared = [mid for mid in left.keys() & right.keys() if left[mid] and right[mid]]
    if not shared:
        return 'Chờ nhãn', 'Chưa tính'
    matched = sum(left[mid] == right[mid] for mid in shared)
    return f'{matched}/{len(shared)}', f'{matched / len(shared):.2%}'

def render():
    rows = load(DIRECTORY / 'hand-labels.csv')
    if len(rows) != 30 or len({row['ma_tin'] for row in rows}) != 30:
        raise ValueError('Human sheet must contain 30 unique message IDs.')
    expected = set(HUMANS + ['ma_tin', 'nhan_chot'])
    if not expected <= rows[0].keys():
        raise ValueError('Human sheet requires all three human columns and nhan_chot.')
    if {int(row['stt']) for row in rows} != set(range(1, 31)):
        raise ValueError('Human sheet requires stt 1 through 30 for the fixed evaluation split.')
    for row in rows:
        for column in HUMANS + ['nhan_chot']:
            value = row[column].strip()
            if value and value not in LABELS:
                raise ValueError(f"Unknown label in {row['ma_tin']} / {column}: {value}")
            row[column] = value
    people = {column: {row['ma_tin']: row[column] for row in rows} for column in HUMANS}
    result = []
    for first, second in combinations(HUMANS, 2):
        result.append([f'{first} với {second}', *agreement(people[first], people[second])])
    complete = [row for row in rows if all(row[column] for column in HUMANS)]
    if complete:
        same = sum(len({row[column] for column in HUMANS}) == 1 for row in complete)
        result.append(['Cả ba cùng nhãn', f'{same}/{len(complete)}', f'{same/len(complete):.2%}'])
    else:
        result.append(['Cả ba cùng nhãn', 'Chờ nhãn', 'Chưa tính'])
    kappa_text = 'Fleiss kappa chờ phiếu có đủ ba bộ nhãn.'
    if complete:
        ratings = Counter(row[column] for row in complete for column in HUMANS)
        observed = sum(sum(count*(count-1) for count in Counter(row[column] for column in HUMANS).values())/6 for row in complete)/len(complete)
        chance = sum((count/(len(complete)*3))**2 for count in ratings.values())
        if chance < 1:
            kappa_text = f'Fleiss kappa trên {len(complete)} tin có đủ ba bộ nhãn là {(observed-chance)/(1-chance):.3f}.'
        else:
            kappa_text = 'Fleiss kappa không xác định khi mọi nhãn đều cùng một loại.'
    gold = {row['ma_tin']: row['nhan_chot'] for row in rows}
    first_half = {row['ma_tin'] for row in rows if int(row['stt']) <= 15}
    validation = set(gold) - first_half
    baseline_rows = load(DIRECTORY / 'model-v1-hand.csv')
    baseline = {row['ma_tin']: row['nhan_A'] for row in baseline_rows}
    if len(baseline_rows) != 30 or set(baseline) != set(gold):
        raise ValueError('Baseline must contain the same 30 unique message IDs as the human sheet.')
    if any(label not in LABELS for label in baseline.values()):
        raise ValueError('Baseline contains an unknown label.')
    for description, subset in [('v1 toàn phiếu', set(gold)), ('v1 nửa sửa prompt', first_half), ('v1 nửa giữ lại', validation)]:
        result.append([description, *agreement({mid: gold[mid] for mid in subset}, baseline)])
    v2_path = DIRECTORY / 'model-v2-hand.csv'
    if v2_path.exists():
        revised = {row['ma_tin']: row['nhan_A'] for row in load(v2_path)}
        result.append(['v2 nửa giữ lại', *agreement({mid: gold[mid] for mid in validation}, revised)])
    else:
        result.append(['v2 nửa giữ lại', 'Chờ chạy v2 sau sửa prompt', 'Chưa tính'])
    confusion = Counter((gold[mid], prediction) for mid, prediction in baseline.items() if gold.get(mid))
    confusion_rows = [[label] + [confusion[label, predicted] if confusion else 'Chờ' for predicted in LABELS] for label in LABELS]
    errors = [mid for mid in gold if gold[mid] and mid in baseline and gold[mid] != baseline[mid]]
    reviewed_errors = {
        'T00404': 'Tin bảo AI trật tự nối tiếp yêu cầu đừng hỏi, model đã hiểu thành hỏi cách học.',
        'T01432': 'Có lập luận đặt điều kiện dừng khi agent thiếu tool, model chỉ coi là đáp theo khuôn.',
        'T01301': 'AI ngay trước yêu cầu chọn phần chưa rõ, đây là đáp ngắn theo luật 11.',
    }
    error_rows = [[mid, gold[mid], baseline[mid], reviewed_errors.get(mid, 'Cần đọc ngữ cảnh để xác nhận nguyên nhân')] for mid in errors[:3]]
    if not error_rows:
        error_rows = [['Chờ nhãn chốt' if not any(gold.values()) else 'Chưa có lỗi trong phần đã chốt', '', '', '']]
    progress = [[column, sum(bool(row[column]) for row in rows), 30] for column in HUMANS + ['nhan_chot']]
    reference = json.loads((DIRECTORY / 'main-reference.json').read_text(encoding='utf-8'))
    assisted = bool(reference.get('annotation_3_origin')) or any('N3 AI hỗ trợ' in row.get('ghi_chu', '') for row in rows)
    provenance = ''
    if assisted:
        provenance = ('Cột nhan_nguoi_3 được Codex gpt-6.1-sol đọc và điền theo yêu cầu người dùng ở commit c735d1a. '
                      'Các nhãn N3 nhập từ main giữ cùng giá trị, ghi chú hiện theo bản chốt của nhóm. '
                      'Mức khớp liên quan N3 là so sánh với nhãn AI hỗ trợ. '
                      'Nhóm cần ghi nhận phần tự kiểm thực tế để bảo vệ cách thực hiện yêu cầu gắn tay độc lập.')
    return '\n\n'.join([
        '## Tiến độ nhãn tay của ba người', table(['Cột', 'Đã điền', 'Tổng tin'], progress),
        provenance,
        '## Độ khớp', table(['So sánh', 'Khớp / số tin có đủ nhãn', 'Tỷ lệ'], result),
        kappa_text,
        'Chỉ tính trên tin có đủ nhãn của hai bên. Ô trống là chờ dữ liệu. Mẫu số phải đủ 30 để kết luận cho toàn phiếu. V2 chỉ đánh giá trên stt 16–30 sau khi sửa bằng stt 1–15.',
        '## Bảng nhầm lẫn v1 · hàng là nhãn chốt', table(['Nhãn chốt'] + LABELS, confusion_rows),
        '## Ba lỗi cần phân tích', table(['Mã tin', 'Nhãn chốt', 'v1', 'Nguyên nhân'], error_rows),
    ])

if __name__ == '__main__':
    print(render())
