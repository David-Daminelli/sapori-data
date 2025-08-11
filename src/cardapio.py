import json
import pandas as pd
import numpy as np
import os

import warnings
warnings.filterwarnings("ignore", message="Conditional Formatting extension is not supported and will be removed")
DIR_PATH = os.path.dirname(os.path.abspath(__file__))
DB_PATH = os.path.join(DIR_PATH, '..', 'db')

class Cardapio:
  def __init__(self,
               full_db_path = DB_PATH,
               grades_path = DB_PATH,
               weeks_path = DB_PATH):

    self.full_db_path = full_db_path
    self.grades_path = grades_path
    self.weeks_path = weeks_path

    ## db completo com todas as notas
    self._FULL_DB = pd.read_excel(os.path.join(full_db_path, 'cardapio.xlsx'))
    #Lowercase pra não ser casesensitive
    self._FULL_DB['Prato'] = self._FULL_DB['Prato'].str.lower()

    ## db com equivalencia das strings com notas
    self._GRADES_DB = pd.read_csv(os.path.join(grades_path, 'grades.csv'))
    # Mapeamento
    self._GRADES_DICT = dict(zip(self._GRADES_DB['grade'], self._GRADES_DB['value']))

    # db substituindo strings pelas notas
    # Principal DB pra trabalhar
    self._DB = self._FULL_DB.replace(self._GRADES_DICT)
    self._DB['mean'] = self._DB.drop(columns=['Prato','Classificação','Média']).mean(axis=1)

    try:
      self._week_db = pd.read_csv(os.path.join(weeks_path, 'weeks.csv'))
    except:
      print('Não existe arquivo semanal.')

  def import_week_json(self, path):
    with open(path, 'r', encoding='utf-8') as f:
      dj = json.load(f)

    regs = []
    # Normaliza os dados para criar dataframe
    for date, categs in dj.items():
      for cat, itms in categs.items():
        if isinstance(itms, str):
          itms = [itms]
        for it in itms:
          regs.append({
            'date': date,
            'category': cat,
            'item' : it
          })

    week_df = pd.DataFrame(regs)
    week_df['item'] = week_df['item'].str.lower()
    week_df = week_df.replace('ovos cozidos', 'ovozido').\
                      replace('ovo cozido', 'ovozido').\
                      replace('ovos fritos', 'ovo frito').\
                      replace('abóbora', 'abróba').\
                      replace('abobrinha', 'abrobinha').\
                      replace('pudim de pão', 'pudim de padaria')

    # verifica itens faltantes
    verify = week_df[(week_df['category'].isin(['Prato Principal', 'Guarnição', 'Sobremesa']))]['item']
    mask = ~verify.isin(self._DB['Prato'])
    missing = verify.loc[mask]
    if not missing.empty:
      print('Missing Values!')
      for i in missing:
        print(i)
      raise Exception('Missing Values')
    self._add_week_db(week_df, path)

  def _add_week_db(self, df, path):
    OUTPATH = os.path.join(self.weeks_path, 'weeks.csv')
    if not os.path.exists(OUTPATH): # Se não existir o arquivo, cria
      df.to_csv(OUTPATH, index=False)
    else : # Caso exista:
      exist_df = pd.read_csv(OUTPATH)

      merged_df = pd.concat([exist_df, df], ignore_index=True)
      dups = merged_df[merged_df.duplicated(keep=False)].drop_duplicates()
      if not dups.empty: # Se tiver duplicadas, não faz nada
        print(f'Duplicates on {path}')
        pass
      else: # Se não tiver
        # checa se tme itens faltando após o merge e salva
        mask = (merged_df['category'].isin(['Prato Principal', 'Guarnição', 'Sobremesa']))
        verify = merged_df[mask]['item']
        mask = ~verify.isin(self.DB['Prato'])
        missing = verify.loc[mask]
        if not missing.empty:
          print('Missing Values!')
          for i in missing:
            print(i)
          raise Exception('Missing Values')
        # Salva se estiver tudo ok
        merged_df.to_csv(OUTPATH, mode='a', header=False, index=False)
        self._week_db = merged_df

  @property
  def FULL_DB(self):
    return self._FULL_DB.copy()

  @property
  def GRADES_DB(self):
    return self._GRADES_DB.copy()

  @property
  def GRADES_DICT(self):
    return self._GRADES_DICT.copy()

  @property
  def DB(self):
    return self._DB.copy()

  @property
  def MEANS_DICT(self):
    return self._MEANS_DICT.copy()

  @property
  def week_db(self):
    return self._week_db.copy()

  def mean_dict(self, person='mean'):
    normalized_grade = self.DB[person]/4 * 10
    return dict(zip(self.DB['Prato'], normalized_grade))

  def daily_mean(self, person='mean', method='rms'):
    map_dict = self.mean_dict(person)
    df = self.week_db
    df['grades'] = df['item'].map(map_dict)
    group_df = df.groupby(['date', 'category'])['grades'].max().unstack()
    if method == 'rms':
      group_df['mean'] = np.sqrt((group_df**2).mean(axis=1))
    elif method == 'mean':
      group_df['mean'] = group_df.mean(axis=1)
    group_df = group_df.reset_index()
    group_df['datetime'] = pd.to_datetime(group_df['date'], format='%d/%m/%Y')
    return group_df