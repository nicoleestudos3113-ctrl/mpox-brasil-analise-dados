# Mpox no Brasil | 2022–2026

Análise exploratória e estatística das notificações de Mpox no Brasil, com dados do OpenDataSUS. O projeto cobre a preparação e validação da base, estatística descritiva, comparações temporais, regionais e demográficas, correlação, regressão e projeção exploratória para 2027.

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

# Mpox no Brasil (2022–2026): painel de gráficos em Excel

Planilha com **16 gráficos**, cada um em sua própria aba, a partir de **75.417 notificações de Mpox** (maio/2022 a setembro/2026). Todas as tabelas de apoio usam **fórmulas** (`COUNTIFS`, `SUMPRODUCT`) sobre a aba `Dados`, então tudo se atualiza se a base mudar.

## Gráficos incluídos

| Perfil | Tempo | Território | Clínico e qualidade |
|---|---|---|---|
| Faixa etária | Notificações por ano | Notificações por estado | HIV e IST ativa (confirmados) |
| Sexo | Confirmados por ano | Estado por ano | Sintomas mais registrados |
| Raça/cor | Pico de 2022 (mês a mês) | Taxa de confirmação por estado | Classificação final |
| Pirâmide etária | Curva mensal 2022–2026 | | Campos ignorados ou vazios |
| | Atraso sintomas → notificação | | |

## Alguns resultados

- **2022 concentrou 65% das notificações** (49.406 de 75.417), com pico em **agosto de 2022** (17.583 notificações, cerca de 36% do ano).
- **São Paulo** responde por cerca de 37% das notificações do país.
- **Homens** são cerca de 65% das notificações, e a faixa de **20 a 29 anos** é a mais afetada.
- **19,7%** das notificações foram classificadas como confirmadas (14.860).

## Premissas e limitações

- A planilha não traz legenda para `classi_fin`. Assumi **1 = confirmado** e **2 = descartado**. Para mudar, edite a célula `B3` da aba *Confirmados por Ano* e os gráficos se atualizam.
- Há **2 idades inválidas** (acima de 110 anos), **176 registros sem UF** e **948 sem data de início dos sintomas**. Eles contam nos totais, mas ficam fora dos gráficos correspondentes.
- **HIV e IST ativa** têm muitos valores "ignorados" (23% e 72% entre os confirmados). Interprete as barras cinzas como falta de informação.
- **2026 é um ano parcial** (dados até 09/09/2026).
- Texto azul nas abas = parâmetro editável (faixas, códigos, rótulos).

## Como usar

Abra o arquivo `mpox_dados_graficos.xlsx` no Excel. A aba `Dados` tem a base, a aba `Resumo` traz a legenda dos códigos, e as demais abas têm um gráfico cada.

# Mpox no Brasil (2022–2026): análise exploratória e estatística em Excel

A análise foi desenvolvida diretamente no Microsoft Excel, utilizando os dados originais disponibilizados pelo OpenDataSUS, referentes ao período de 2022 a 2026.

O trabalho envolve a consolidação das bases de dados, a organização das informações e a construção individual das tabelas, fórmulas estatísticas e gráficos, permitindo a conferência e interpretação dos resultados em cada etapa.

## Metodologia

- Consolidação dos cinco arquivos originais em uma única base de dados.
- Organização e tratamento das informações.
- Construção de tabelas dinâmicas.
- Aplicação individual de fórmulas matemáticas e estatísticas.
- Comparação entre notificações e casos confirmados.
- Cálculo dos percentuais de confirmação.
- Análise da distribuição temporal, geográfica e demográfica.
- Elaboração de tabelas e gráficos comparativos.
- Análise do comportamento histórico das notificações.

## Análises estatísticas realizadas

### Estatística descritiva

- Média aritmética
- Mediana
- Moda
- Amplitude
- Variância
- Desvio padrão
- Coeficiente de variação

### Análises comparativas

- Distribuição anual e mensal.
- Comparação entre estados brasileiros.
- Distribuição por sexo e raça/cor.
- Comparação entre notificações e casos confirmados.
- Percentuais de confirmação.

### Correlação e regressão

- Correlação de Pearson.
- Regressão linear.
- Regressão quadrática.
- Análise de tendências temporais.

## Projeção exploratória para 2027

A partir da série histórica de 2022 a 2026, foi desenvolvida uma projeção exploratória para 2027 utilizando um modelo de regressão quadrática.

Foram elaboradas estimativas mensais e anuais, acompanhadas de tabelas, gráficos e indicadores para facilitar a visualização e interpretação dos resultados.

### Limitações da projeção

- Os dados de 2026 correspondem a um período parcial.
- O comportamento atípico do surto de 2022 influencia o ajuste dos modelos.
- A regressão quadrática representa uma extrapolação matemática da série histórica.
- Os resultados da avaliação histórica dos modelos demonstram limitações em sua capacidade preditiva.
- Os valores projetados devem ser interpretados como estimativas exploratórias, e não como previsões epidemiológicas confiáveis.

## Tecnologias utilizadas

- Microsoft Excel
- Tabelas dinâmicas
- Funções matemáticas e estatísticas
- Gráficos e visualização de dados
- Modelos de regressão

## Arquivo da análise

A planilha completa, contendo as tabelas, fórmulas, gráficos e projeções, está disponível no repositório:

[Análise estatística de Mpox em Excel](./mpox_analise_estatistica.xlsx)

## Status da análise em Excel

✅ Concluída — análise exploratória e estatística, visualizações e projeção exploratória para 2027 finalizadas.

## Autores

- **Nicole S. Damaceno**: [LinkedIn](https://www.linkedin.com/in/nicole-s-damaceno-182886363/)
- **Rafaela De Agustini Ramirez**: [LinkedIn](https://www.linkedin.com/in/rafaela-r-5800571ab)
- **Kauã Kewen**: [LinkedIn](https://www.linkedin.com/in/kauakewen)
