# Análise de Gastos com Python

Projeto desenvolvido para análise de gastos a partir de um arquivo CSV, utilizando uma implementação manual e uma com biblioteca pandas.

---

## Objetivo

O objetivo desse projeto é demonstrar desde a lógica básica até o uso de ferramentas mais avançadas para análise e visualização de dados em python.

---

## Tecnologias utilizadas

* Python
* Pandas
* Matplotlib

---

## Estrutura do projeto

* analise_de_dados_manual.py: implementação com lógica básica de algoritmos.
* analise_de_dados_pandas.py: análise com pandas.
* gastos.csv: base de dados usada como exemplo.
* grafico.png: visualização dos dados organizados em gráfico.
---

## Abordagens

### 1. Implementação manual

* Leitura do arquivo CSV
* Uso de listas e dicionários
* Estrutura de repetição (`for`)
* Condicionais (`if/else`)
---

### 2. Implementação com pandas

Após compreender a lógica manualmente, foi utilizada a biblioteca pandas para otimizar o processo:

* Leitura de dados com `read_csv`
* Agrupamento com `groupby`
* Soma com `sum`
* Ordenação com `sort_values`

---

## Visualização de dados

Foi utilizado matplotlib para gerar um gráfico de barras com os gastos por categoria.

![Gráfico de Gastos](grafico.png)

---

## Como executar

1. Instale as dependências:

```bash
pip install pandas matplotlib
```

2. Execute o script:

```bash
python pandas_app.py
```

---

## Exemplo de dados (`gastos.csv`)

```
Categoria,Valor
Alimentação,50
Transporte,20
Alimentação,30
Lazer,100
```

---

## Saída esperada

Relatório de gastos por categoria e gráfico com os valores organizados do maior para o menor.

---

