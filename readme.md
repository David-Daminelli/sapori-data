# Avaliação do cardápio

Scripts para computar avaliação do cardapio da Sapori

## Como utilizar

Clone o repositório

```bash
git clone https://github.com/David-Daminelli/sapori-data.git
```

O arquivo `src/example.ipynb` contém um exemplo de como utilizar o script.

Modifique o caminho para os arquivos `cardapio.xlsx`, `grades.csv` e `weeks.csv` (pode ser absoluto ou relativo) caso necessário. Lembre de baixar uma cópia de `cardapio.xlsx`.

# Incluindo dados da semana

Para incluir dados da semana, eu pedi ao ChatGPT que pegasse os dados de um print do cardápio e formatasse da seguinte forma (exemplo):

```json
{
  "04/08/2025": {
    "Prato Principal": [
      "Bife Grelhado a Fricandole",
      "Filé de Dourado",
      "Ovos Cozidos",
      "Fritada de Legumes"
    ],
    "Guarnicao": [
      "Macarrão ao Sugo",
      "Maxixe"
    ],
    "Saladas": [
      "Alface",
      "Tomate",
      "Abóbora",
      "Trigo com Palmito",
      "Molho de Alho"
    ],
    "Sopa": "Caldinho de Feijão",
    "Sobremesa": [
      "Quindim",
      "Pêra",
      "Compota de Goiaba Diet",
      "Gelatina Original",
      "Gelatina Diet"
    ]
  }
}
```