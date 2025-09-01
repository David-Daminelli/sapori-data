from cardapio import Cardapio
import os
BASE_DIR =  os.path.dirname(os.path.abspath(__file__))
DB_PATH = os.path.join(BASE_DIR, '..', 'db')

C = Cardapio(
            full_db_path  = DB_PATH,
            grades_path   = DB_PATH,
            weeks_path    = DB_PATH
            )

files = [x for x in os.listdir(DB_PATH) if x.endswith('.json')]

for f in files:
  pth = os.path.join(DB_PATH, f)
  C.import_week_json(pth)