from cardapio import Cardapio
import os
import shutil
BASE_DIR =  os.path.dirname(os.path.abspath(__file__))
DB_PATH = os.path.join(BASE_DIR, '..', 'db')

XLSX = 'cardapio.xlsx'
OG_PATH = r'C:\Users\david.daminelli\OneDrive - CNPEM - Centro Nacional de Pesquisa em Energia e Materiais\Integrantes\cardapio'
OG_PATH = os.path.normpath(OG_PATH)

shutil.copy(
  os.path.join(OG_PATH, XLSX),
  os.path.join(DB_PATH, XLSX)
)

C = Cardapio(
            full_db_path  = DB_PATH,
            grades_path   = DB_PATH,
            weeks_path    = DB_PATH
            )

files = [x for x in os.listdir(DB_PATH) if x.endswith('.json')]

for f in files:
  pth = os.path.join(DB_PATH, f)
  C.import_week_json(pth)