import csv
import io
from datetime import datetime

FIELD = ["id", "trans_date", "trans_type", "category", "amount", "description", "payment_method", "memo"]
print("데이터 읽기")
def parse_sales(raw):
    if len(raw) > 100_000:
        raise ValueError('파일은 100KB 이하로 준비하세요.')
    try:
        text = raw.decode('utf-8-sig')
        reader = csv.DictReader(io.StringIO(text), strict=True)
        if reader.fieldnames != FIELD:
            raise ValueError('필수 열 순서: id, trans_date, trans_type, category, amount, description, payment_method, memo')
        rows=[]
        for number, source in enumerate(reader, 2):
            # 기본 조건
            if len(rows)>=1000:
                raise ValueError('데이터는 1000행 이하로 준비하세요.')
            if set(source)!= set(FIELD) or None in source.values():
                raise ValueError(f'{number}번째 레코드의 열을 확인하세요.')
            # 데이터 항목
            id = source['id'].strip()   # int
            try:
                date = datetime.strptime(
                            source['trans_date'].strip(),
                            "%Y-%m-%d %H:%M"
                        )   # YYYY-MM-DD HH:mm
            except ValueError as exc:
                raise ValueError(f'{number}번째 레코드의 날짜 또는 데이터 형식을 확인하세요.') from exc
            trans_type = source['trans_type'].strip() # 지출/수입
            category = source['category'].strip()
            try:
                amount = int(source['amount'].strip())
            except ValueError as exc:
                raise ValueError(f'{number}번째 레코드의 금액 또는 데이터 형식을 확인하세요.') from exc
            description = source['description'].strip()
            payment_method = source['payment_method'].strip()
            memo = source['memo'].strip()
            # 필요한 조건은 나중에 걸자
            # 데이터 유효성 검사
            if not any(trans_type == keyword for keyword in ("지출", "수입")):
                raise ValueError(f'{number}번째 레코드: trans_type은 지출 혹은 수입으로 입력하세요.')
            if len(description) > 40:
                raise ValueError(f'{number}번째 레코드: description은 1~20글자 입니다.')
            if len(memo) > 40:
                raise ValueError(f'{number}번째 레코드: memo는 1~40글자 입니다.')
            # 한줄 쌓기
            row_dict = {
                'id': id,
                'trans_date': date,
                'trans_type': trans_type,
                'category': category,
                'amount': amount,
                'description': description,
                'payment_method': payment_method,
                'memo': memo
            }
            rows.append(row_dict)
        return rows
    except UnicodeDecodeError as exc:
        raise ValueError('UTF-8 CSV를 사용하세요.') from exc
    except csv.Error as exc:
        raise ValueError('CSV 형식을 확인하세요.') from exc

def summarize(rows, filter):
    by_product= {}
    for row in rows:
        name = row[filter]
        by_product[name] = by_product.get(name, 0) + row['amount']
    return {'revenue': sum(by_product.values()),
            'quantity': sum(row['quantity'] for row in rows),
            'by_product': by_product}