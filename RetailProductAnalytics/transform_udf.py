import json 
import datetime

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
        record = json.loads(element.replace("'","\""))

        #Data cleaning and validation
        record['event_id']=record.get('event_id','')
        record['event_type']=record.get('event_type','').lower()
        record['status']=record.get('status','').upper()

        #enriching the data
        if record.get('price',0)>10000:
            record['price_range']='High'
        elif record.get('price',0)>100 and record.get('price',0)<=10000:
            record['price_range']='Standard'
        else:
            record['price_range']='Low'

        # Handling missing or invalid values with defaults
        record['sku'] = record.get('sku', 0)
        record['quantity'] = record.get('quantity', 0.0)
        record['price'] = record.get('price', 0)
        record['event_time'] = record.get('timestamp', '1970-01-01T00:00:00')  # Default to epoch if missing
        record['year']=record.get('timestamp','1970-01-01T00:00:00').strftime('%Y')
        record['month']=record.get('timestamp','1970-01-01T00:00:00').strftime('%m')
        record['day']=record.get('timestamp','1970-01-01T00:00:00').strftime('%d')
        record['yearmonth']=record.get('timestamp','1970-01-01T00:00:00').strftime('%Y%m')

        return json.dumps(record)

    except Exception as e:
        print(f"Failed to tranform the data :{e}")
        raise 