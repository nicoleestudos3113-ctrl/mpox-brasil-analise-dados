# Mpox no Brasil | 2022–2026

Análise exploratória e estatística das notificações de Mpox no Brasil, com dados do OpenDataSUS. O projeto cobre a preparação e validação da base, estatística descritiva, comparações temporais, regionais e demográficas, correlação e regressão.

## Dados

- **Fonte:** cinco arquivos CSV do OpenDataSUS (2022 a 2026) e dicionário de dados de 26/05/2026.
- **Volume:** 75.417 notificações, das quais 14.860 confirmadas laboratorialmente.
- **Cobertura:** de 13/05/2022 a 09/09/2026.
- **Unidade de análise:** notificação, e não pessoa única.

## Etapas da análise

1. Importação e auditoria dos arquivos
2. Seleção de variáveis
3. Validação de idades e datas
4. Decodificação das variáveis categóricas
5. Estatística descritiva das contagens mensais
6. Comparação por ano, estado, região, perfil demográfico, clínico e idade
7. Correlação de Pearson e Spearman
8. Regressão linear e quadrática, média móvel e avaliação em período histórico de teste

## Principais resultados

Os resultados consideram as notificações confirmadas laboratorialmente.

| Ano da notificação | Confirmados |
|---|---|
| 2022 | 10.591 |
| 2023 | 778 |
| 2024 | 1.989 |
| 2025 | 1.073 |
| 2026 (até 09/09) | 429 |

- **Pico:** 4.185 notificações em agosto de 2022.
- **Distribuição mensal (jun/2022 a ago/2026):** média de 291,33 e mediana de 86. A diferença reflete o peso do surto de 2022.
- **Região de residência:** o Sudeste concentra 9.188 casos (61,8%). São Paulo responde por 40,2% do total e o Rio de Janeiro por 13,9%.
- **Sexo:** 92,95% masculino e 6,84% feminino.
- **Idade:** média de 33,1 anos e mediana de 32. A faixa de 30 a 59 anos reúne 62,8% dos casos.
- **HIV:** 35,98% sim, 40,58% não e 23,44% ignorado.
- **Modelos:** no período de teste (out/2025 a ago/2026), a referência constante (MAE 24,09) superou as regressões linear (458,10) e quadrática (954,77). As regressões descrevem o histórico, mas não servem para previsão.

## Limitações

- As contagens não são ajustadas pela população e, portanto, não representam taxas de incidência.
- Não há identificador individual validado. Registros repetidos foram mantidos.
- O dicionário descreve a idade em códigos de quatro dígitos, mas os arquivos trazem valores simples. A interpretação em anos é provisória.
- Há 452 registros com início dos sintomas posterior à notificação. Eles foram sinalizados, sem correção.
- O campo de IST ativa está ignorado em 72,24% dos confirmados.
- Os dados de 2026 podem estar incompletos.
- Correlação não implica causalidade, e a série apresenta autocorrelação.

## Tecnologias

Python, Jupyter Notebook / Google Colab, pandas, NumPy, Matplotlib, scikit-learn e IPython.

## Como executar

1. Clone este repositório.
2. Instale as dependências:

   ```bash
   pip install pandas numpy matplotlib scikit-learn jupyter
   ```

3. Baixe os dados no OpenDataSUS e salve-os na mesma pasta do notebook, com os nomes `MPX_2022_OPENDATASUS.csv` até `MPX_2026_OPENDATASUS.csv`.
4. Abra o notebook:

   ```bash
   jupyter notebook Mpox_Dados.ipynb
   ```

No Google Colab, o notebook solicita o upload dos arquivos caso não os encontre.

Os resultados acima correspondem aos arquivos usados na análise. Versões mais recentes da base podem gerar números diferentes.

## Autoras

- **Nicole S. Damaceno**: [LinkedIn](https://www.linkedin.com/in/nicole-s-damaceno-182886363/)
- **Rafaela De Agustini Ramirez**: [LinkedIn](https://www.linkedin.com/in/rafaela-r-5800571ab)
- **Kauã Kewen**: linkedin.com/in/kauakewen 
