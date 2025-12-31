"""
사주팔자 계산 유틸리티
"""
from datetime import datetime
from typing import Dict, Tuple

# 천간 (Heavenly Stems)
HEAVENLY_STEMS = ['갑', '을', '병', '정', '무', '기', '경', '신', '임', '계']
STEMS_ENGLISH = ['Gab', 'Eul', 'Byeong', 'Jeong', 'Mu', 'Gi', 'Gyeong', 'Sin', 'Im', 'Gye']

# 지지 (Earthly Branches)
EARTHLY_BRANCHES = ['자', '축', '인', '묘', '진', '사', '오', '미', '신', '유', '술', '해']
BRANCHES_ENGLISH = ['Ja', 'Chuk', 'In', 'Myo', 'Jin', 'Sa', 'O', 'Mi', 'Sin', 'Yu', 'Sul', 'Hae']

# 십이지 (Zodiac Animals)
ZODIAC_ANIMALS = ['쥐', '소', '호랑이', '토끼', '용', '뱀', '말', '양', '원숭이', '닭', '개', '돼지']
ZODIAC_ENGLISH = ['Rat', 'Ox', 'Tiger', 'Rabbit', 'Dragon', 'Snake', 'Horse', 'Goat', 'Monkey', 'Rooster', 'Dog', 'Pig']

# 오행 (Five Elements)
FIVE_ELEMENTS = {
    '갑': '목', '을': '목',
    '병': '화', '정': '화',
    '무': '토', '기': '토',
    '경': '금', '신': '금',
    '임': '수', '계': '수'
}

# 지지별 오행
BRANCH_ELEMENTS = {
    '인': '목', '묘': '목',
    '사': '화', '오': '화',
    '진': '토', '술': '토', '축': '토', '미': '토',
    '신': '금', '유': '금',
    '자': '수', '해': '수'
}

# 음양
YIN_YANG = {
    '갑': '양', '을': '음',
    '병': '양', '정': '음',
    '무': '양', '기': '음',
    '경': '양', '신': '음',
    '임': '양', '계': '음'
}

# 월별 지지 (양력 기준 근사치)
MONTH_BRANCHES = {
    2: '인', 3: '묘', 4: '진', 5: '사', 6: '오', 7: '미',
    8: '신', 9: '유', 10: '술', 11: '해', 12: '자', 1: '축'
}

# 시간별 지지
HOUR_BRANCHES = {
    (23, 1): '자', (1, 3): '축', (3, 5): '인', (5, 7): '묘',
    (7, 9): '진', (9, 11): '사', (11, 13): '오', (13, 15): '미',
    (15, 17): '신', (17, 19): '유', (19, 21): '술', (21, 23): '해'
}


def get_year_pillar(year: int) -> Tuple[str, str]:
    """년주 계산 (Year Pillar)"""
    # 갑자년(1984)을 기준으로 계산
    base_year = 1984
    year_diff = year - base_year

    stem_index = year_diff % 10
    branch_index = year_diff % 12

    stem = HEAVENLY_STEMS[stem_index]
    branch = EARTHLY_BRANCHES[branch_index]

    return stem, branch


def get_month_pillar(year: int, month: int) -> Tuple[str, str]:
    """월주 계산 (Month Pillar)"""
    # 간단한 근사치 계산 (실제로는 절기 기준)
    branch = MONTH_BRANCHES.get(month, '인')

    # 월간 계산 (년간에 따라 다름)
    year_stem_index = (year - 1984) % 10
    month_stem_base = {
        0: 2, 5: 2,  # 갑기년
        1: 4, 6: 4,  # 을경년
        2: 6, 7: 6,  # 병신년
        3: 8, 8: 8,  # 정임년
        4: 0, 9: 0,  # 무계년
    }

    base = month_stem_base.get(year_stem_index, 0)
    stem_index = (base + month - 1) % 10
    stem = HEAVENLY_STEMS[stem_index]

    return stem, branch


def get_day_pillar(date: datetime) -> Tuple[str, str]:
    """일주 계산 (Day Pillar)"""
    # 기준일: 1984-01-01 = 갑자일
    base_date = datetime(1984, 1, 1)
    days_diff = (date - base_date).days

    stem_index = days_diff % 10
    branch_index = days_diff % 12

    stem = HEAVENLY_STEMS[stem_index]
    branch = EARTHLY_BRANCHES[branch_index]

    return stem, branch


def get_hour_pillar(hour: int, day_stem: str) -> Tuple[str, str]:
    """시주 계산 (Hour Pillar)"""
    # 시지 찾기
    branch = '자'
    for (start, end), b in HOUR_BRANCHES.items():
        if start <= hour < end or (start > end and (hour >= start or hour < end)):
            branch = b
            break

    # 시간 계산 (일간에 따라 다름)
    day_stem_index = HEAVENLY_STEMS.index(day_stem)
    hour_branch_index = EARTHLY_BRANCHES.index(branch)

    # 간단한 계산식
    stem_index = ((day_stem_index % 5) * 2 + hour_branch_index) % 10
    stem = HEAVENLY_STEMS[stem_index]

    return stem, branch


def calculate_saju(birth_year: int, birth_month: int, birth_day: int,
                   birth_hour: int, gender: str) -> Dict:
    """
    사주팔자 계산

    Args:
        birth_year: 출생년도
        birth_month: 출생월
        birth_day: 출생일
        birth_hour: 출생시간 (24시간 형식)
        gender: 성별 ('남' 또는 '여')

    Returns:
        사주 정보 딕셔너리
    """
    birth_date = datetime(birth_year, birth_month, birth_day, birth_hour)

    # 사주팔자 계산
    year_stem, year_branch = get_year_pillar(birth_year)
    month_stem, month_branch = get_month_pillar(birth_year, birth_month)
    day_stem, day_branch = get_day_pillar(birth_date)
    hour_stem, hour_branch = get_hour_pillar(birth_hour, day_stem)

    # 띠 계산
    zodiac_index = (birth_year - 4) % 12
    zodiac = ZODIAC_ANIMALS[zodiac_index]

    # 오행 분석
    elements = {
        '목': 0, '화': 0, '토': 0, '금': 0, '수': 0
    }

    for stem in [year_stem, month_stem, day_stem, hour_stem]:
        element = FIVE_ELEMENTS[stem]
        elements[element] += 1

    for branch in [year_branch, month_branch, day_branch, hour_branch]:
        element = BRANCH_ELEMENTS[branch]
        elements[element] += 1

    # 음양 분석
    yang_count = sum(1 for stem in [year_stem, month_stem, day_stem, hour_stem]
                     if YIN_YANG[stem] == '양')
    yin_count = 4 - yang_count

    saju_data = {
        'birth_info': {
            'year': birth_year,
            'month': birth_month,
            'day': birth_day,
            'hour': birth_hour,
            'gender': gender
        },
        'four_pillars': {
            'year': {'stem': year_stem, 'branch': year_branch, 'full': f'{year_stem}{year_branch}'},
            'month': {'stem': month_stem, 'branch': month_branch, 'full': f'{month_stem}{month_branch}'},
            'day': {'stem': day_stem, 'branch': day_branch, 'full': f'{day_stem}{day_branch}'},
            'hour': {'stem': hour_stem, 'branch': hour_branch, 'full': f'{hour_stem}{hour_branch}'}
        },
        'zodiac': {
            'korean': zodiac,
            'index': zodiac_index
        },
        'elements': elements,
        'dominant_element': max(elements, key=elements.get),
        'weak_element': min(elements, key=elements.get),
        'yin_yang': {
            'yang': yang_count,
            'yin': yin_count,
            'dominant': '양' if yang_count > yin_count else '음' if yin_count > yang_count else '균형'
        },
        'day_master': day_stem  # 일간 (가장 중요)
    }

    return saju_data


def get_saju_text(saju_data: Dict) -> str:
    """사주 정보를 텍스트로 변환"""
    fp = saju_data['four_pillars']
    text = f"""
사주팔자:
    시주(時柱): {fp['hour']['full']}
    일주(日柱): {fp['day']['full']}
    월주(月柱): {fp['month']['full']}
    년주(年柱): {fp['year']['full']}

기본 정보:
- 띠: {saju_data['zodiac']['korean']}띠
- 일간(日干): {saju_data['day_master']}
- 성별: {saju_data['birth_info']['gender']}

오행 분포:
- 목(木): {saju_data['elements']['목']}
- 화(火): {saju_data['elements']['화']}
- 토(土): {saju_data['elements']['토']}
- 금(金): {saju_data['elements']['금']}
- 수(水): {saju_data['elements']['수']}
- 강한 오행: {saju_data['dominant_element']}
- 약한 오행: {saju_data['weak_element']}

음양 분포:
- 양: {saju_data['yin_yang']['yang']}
- 음: {saju_data['yin_yang']['yin']}
- 음양 성향: {saju_data['yin_yang']['dominant']}
""".strip()

    return text


def get_compatible_zodiacs(zodiac_index: int) -> Dict[str, list]:
    """띠 궁합 계산"""
    # 삼합(三合) 관계
    samhap = {
        0: [4, 8],   # 쥐 - 용, 원숭이
        1: [5, 9],   # 소 - 뱀, 닭
        2: [6, 10],  # 호랑이 - 말, 개
        3: [7, 11],  # 토끼 - 양, 돼지
        4: [0, 8],   # 용 - 쥐, 원숭이
        5: [1, 9],   # 뱀 - 소, 닭
        6: [2, 10],  # 말 - 호랑이, 개
        7: [3, 11],  # 양 - 토끼, 돼지
        8: [0, 4],   # 원숭이 - 쥐, 용
        9: [1, 5],   # 닭 - 소, 뱀
        10: [2, 6],  # 개 - 호랑이, 말
        11: [3, 7]   # 돼지 - 토끼, 양
    }

    # 육합(六合) 관계
    yukhap = {
        0: 1, 1: 0,    # 쥐-소
        2: 11, 11: 2,  # 호랑이-돼지
        3: 10, 10: 3,  # 토끼-개
        4: 9, 9: 4,    # 용-닭
        5: 8, 8: 5,    # 뱀-원숭이
        6: 7, 7: 6     # 말-양
    }

    # 상충(相沖) 관계
    conflict = (zodiac_index + 6) % 12

    best_matches = samhap.get(zodiac_index, [])
    if zodiac_index in yukhap:
        best_matches.append(yukhap[zodiac_index])

    return {
        'best': [ZODIAC_ANIMALS[i] for i in best_matches],
        'worst': [ZODIAC_ANIMALS[conflict]]
    }
