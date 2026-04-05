
import pandas as pd
# from server.data_processing.Input_Data import load_pickle_as_dataframe
from server.data_processing.Input_Data import load_file_as_dataframe

from .config import cost_input_path, lead_path


cost_df =  load_file_as_dataframe(cost_input_path)

lead_time_df  = load_file_as_dataframe(lead_path)

def _get_col(row, *names):
    for name in names:
        if name in row.index:
            return row[name]
    raise KeyError(f"Missing required column. Tried: {', '.join(names)}")

     # Source Code, Target Code, Lead Time


ORDERING_COST = {}
for _, row in cost_df.iterrows():
    node = _get_col(row, 'Node', 'Node_Code', 'Node Code')
    node_type, node_code = node.split('_')
    if node_type == 'DC':
        key = f'DC_{node_code}'
    elif node_type == 'Warehouse':
        key = f'Warehouse_{node_code}'
    elif node_type == 'Store':
        key = f'Store_{node_code}'
    ORDERING_COST[key] = _get_col(row, 'Ordering_Cost', 'Ordering Cost')

HOLDING_COST = {}
for _, row in cost_df.iterrows():
    node = _get_col(row, 'Node', 'Node_Code', 'Node Code')
    node_type, node_code = node.split('_')
    if node_type == 'DC':
        key = f'DC_{node_code}'
    elif node_type == 'Warehouse':
        key = f'Warehouse_{node_code}'
    elif node_type == 'Store':
        key = f'Store_{node_code}'
    HOLDING_COST[key] = _get_col(row, 'Holding_Cost', 'Holding Cost')

LEAD_TIME1 = {}
for _, row in lead_time_df.iterrows():
    from_code = _get_col(row, 'Source_Code', 'Source Code').split('_')
    to_code = _get_col(row, 'Target_Code', 'Target Code').split('_')

    from_key = f"{from_code[0]}_{from_code[1]}"
    to_key = f"{to_code[0]}_{to_code[1]}"
    LEAD_TIME1[(from_key, to_key)] = _get_col(
        row,
        'Lead_Time',
        'Lead Time',
        'LeadTime',
        'Lead_Time_(Days)',
        'Lead Time (Days)',
    )



Z_SCORE = 1.65

STORE_SCHEDULE=[]

WAREHOUSE_SCHEDULE=[]


