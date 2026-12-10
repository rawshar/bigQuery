import json 
from datetime import datetime

"""

for _ in range(num_of_rows):
            row_key = str(uuid.uuid4())
            row_data={
                "event_id"=row_key,
                "event_type"= random.choice(events),
                "timestamp"= datetime.now().strftime('%Y-%m-%d %H:%M:%S'),
                "sku"= random.uniform(1000,10000000),
                "quantity" = random.uniform(10,2000),
                "price" = random.uniform(1,100000) ,
                "status" = random.choice(statuses)
                }
            data.append(row_data)


"""

def transform_data(element):
    try:
        record = json.loads(element.replace("'", "\""))

        # Cleaning and validation
        record['event_id']   = record.get('event_id') or ''
        record['event_type'] = (record.get('event_type') or '').lower()
        record['status']     = (record.get('status') or '').upper()

        # Numeric fields with safe defaults
        record['sku']      = float(record.get('sku') or 0)
        record['quantity'] = float(record.get('quantity') or 0.0)
        price              = float(record.get('price') or 0)
        record['price']    = price

        # Enrichment
        if price > 10000:
            record['price_range'] = 'High'
        elif price > 100:
            record['price_range'] = 'Standard'
        else:
            record['price_range'] = 'Low'

        # Timestamp: parse the string once, then derive everything from it
        ts_raw = record.get('timestamp') or '1970-01-01 00:00:00'
        ts=datetime.fromisoformat(ts_raw)
              # handles '2026-12-10 11:21:03' and '2026-12-10T11:21:03'

        record['timestamp'] = ts.strftime('%Y-%m-%d %H:%M:%S')
        record['year']      = ts.strftime('%Y')
        record['month']     = ts.strftime('%m')
        record['day']       = ts.strftime('%d')
        record['yearmonth'] = ts.strftime('%Y%m')

        return json.dumps(record)

    except Exception as e:
        print(f"Failed to transform the data: {e}")
        raise