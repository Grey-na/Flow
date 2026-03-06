from datetime import datetime
DATE_FORMAT="%Y-%m-%d"

def get_today()->str:
    return datetime.today().strftime(DATE_FORMAT)

def validate_date(date_str:str)->bool:
    try:
        datetime.strptime(date_str,DATE_FORMAT)
        return True
    except ValueError:
        return False

def parse_date(date_str:str)->datetime:
    return datetime.strptime(date_str,DATE_FORMAT)

def format_date(dt:datetime)->str:
    return dt.strftime("%B %d,%Y")

def format_output(label:str,value:str,width:int=26):
    return f"{label:<{width}}{value}"
