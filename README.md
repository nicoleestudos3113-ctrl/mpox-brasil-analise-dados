# Análise Epidemiológica da Mpox no Brasil | 2022–2026

Estudo exploratório e estatístico das notificações de Mpox no Brasil, utilizando dados públicos do OpenDataSUS. O projeto investiga padrões temporais, geográficos, demográficos e clínicos, além de avaliar modelos estatísticos e desenvolver um cenário exploratório para 2027.

A pesquisa integra conceitos de Ciência de Dados, Ciência da Computação e Saúde Pública, transformando registros epidemiológicos em indicadores para apoiar o monitoramento da doença.

## Objetivos

- Analisar a evolução das notificações e confirmações laboratoriais de Mpox no Brasil.
- Identificar padrões temporais, geográficos, demográficos e clínicos.
- Avaliar a qualidade e a consistência das informações disponíveis.
- Aplicar métodos estatísticos para identificar tendências e correlações.
- Comparar modelos de regressão e avaliar sua capacidade preditiva.
- Elaborar um cenário exploratório de confirmações para 2027.

## Dados utilizados

**Fonte:** OpenDataSUS — conjunto de dados e-SUS Sinan/Mpox.

- Arquivos: cinco bases CSV referentes a 2022–2026.
- Período observado: 13/05/2022 a 09/09/2026.
- Total de registros: 75.417 notificações.
- Casos confirmados laboratorialmente: 14.860 (19,70%).
- Unidade de análise: notificação, e não pessoa única.

## Metodologia e etapas da análise

1. Importação e integração dos cinco arquivos CSV.
2. Auditoria da qualidade e consistência dos dados.
3. Tratamento de valores ausentes e identificação de inconsistências.
4. Seleção e organização das variáveis relevantes.
5. Decodificação das variáveis categóricas com apoio do dicionário de dados.
6. Análise exploratória e estatística descritiva.
7. Comparações temporais, geográficas, demográficas e clínicas.
8. Aplicação de correlações de Pearson e Spearman.
9. Desenvolvimento de regressões linear e polinomial de segundo grau.
10. Validação temporal dos modelos utilizando MAE e RMSE.
11. Elaboração de cenário exploratório para 2027.

## Principais resultados

### Distribuição anual de casos confirmados

| Ano | Confirmados |
|---|---:|
| 2022 | 10.591 |
| 2023 | 778 |
| 2024 | 1.989 |
| 2025 | 1.073 |
| 2026* | 429 |
| **Total** | **14.860** |

*2026 corresponde a um período parcial, até 09/09/2026.*

### Principais indicadores

- **Pico epidemiológico:** agosto de 2022, com 17.583 notificações e 4.185 confirmações.
- **Sexo:** 92,95% das confirmações ocorreram em registros do sexo masculino ao nascimento.
- **Faixa etária:** 96,15% das confirmações estavam concentradas entre adultos de 18 e 59 anos, considerando a interpretação exploratória da variável idade.
- **Distribuição geográfica:** a região Sudeste concentrou 61,83% das confirmações.
- **Estados:** São Paulo apresentou 5.973 confirmações, seguido do Rio de Janeiro, com 2.061.
- **Perfil clínico:** febre (58,08%), cefaleia (37,08%) e dor muscular (29,59%) foram os sintomas mais registrados entre os confirmados.

### Estatística descritiva

Considerando os 51 meses completos da série histórica (junho/2022 a agosto/2026):

| Indicador | Notificações | Confirmados |
|---|---:|---:|
| Média mensal | 1.477,45 | 291,33 |
| Mediana | 446 | 86 |
| Desvio padrão | 3.152,15 | 705,88 |
| Coeficiente de variação | 213,35% | 242,29% |

A diferença entre média e mediana evidencia a influência dos picos registrados durante o surto inicial de 2022.

### Correlações

| Comparação | Pearson | Spearman |
|---|---:|---:|
| Notificações x confirmações | 0,954 | 0,663 |
| Tempo x notificações | -0,444 | -0,374 |
| Tempo x confirmações | -0,432 | -0,332 |

Os resultados indicam associação positiva entre notificações e confirmações, além de uma tendência temporal geral de redução, com oscilações ao longo do período.

## Modelagem estatística e validação

Foram desenvolvidos modelos de regressão linear e polinomial de segundo grau para avaliar o comportamento histórico das séries.

A validação temporal dos casos confirmados utilizou 35 meses para treinamento e 16 meses para teste (maio/2025 a agosto/2026).

| Modelo | MAE | RMSE |
|---|---:|---:|
| Referência constante | 36,19 | 41,54 |
| Regressão linear | 614,62 | 633,65 |
| Regressão quadrática | 1.596,80 | 1.769,77 |

A referência constante apresentou o melhor desempenho no período de teste, demonstrando que os modelos de regressão avaliados não foram adequados para extrapolar o comportamento epidemiológico da série.

## Cenário exploratório para 2027

Com base no último mês completo observado, agosto de 2026, foi elaborado um cenário de estabilidade utilizando a referência constante de 30 confirmações mensais.

- Referência mensal: 30 confirmações.
- Período considerado: 12 meses.
- Total estimado no cenário: 360 confirmações em 2027.

**Importante:** esse resultado representa um cenário matemático condicional, e não uma previsão epidemiológica confiável. Não incorpora possíveis mudanças na circulação viral, vacinação, testagem, sazonalidade ou novos surtos.

## Análise e visualização em Excel

O Microsoft Excel foi utilizado como ferramenta principal do estudo, com apoio do Power Query para integração e tratamento das bases.

Foram desenvolvidas análises utilizando:

- Tabelas dinâmicas.
- Fórmulas matemáticas e estatísticas.
- Indicadores descritivos.
- Correlações e regressões.
- Gráficos temporais e comparativos.
- Análises demográficas, geográficas e clínicas.
- Validação de modelos estatísticos.
- Cenário exploratório para 2027.

## Python e processamento de dados

Como ferramenta complementar, foi utilizado Python no Google Colab, principalmente com a biblioteca pandas, para:

- Leitura e integração dos arquivos CSV.
- Identificação do ano de origem dos registros.
- Inspeção e organização das bases.
- Análises estatísticas complementares.

## Tecnologias utilizadas

- Microsoft Excel
- Power Query
- Python
- Google Colab
- pandas
- Arquivos CSV
- OpenDataSUS

## Limitações do estudo

- Os registros representam notificações, não indivíduos únicos.
- Não foram utilizados denominadores populacionais para calcular taxas de incidência.
- Foram identificadas inconsistências e informações ausentes na base.
- A interpretação da variável idade é provisória, devido à divergência entre os valores disponibilizados e a codificação descrita no dicionário.
- Os dados de 2026 correspondem a um período parcial.
- A ausência de identificador individual validado impede a confirmação de duplicidades.
- Os modelos avaliados apresentaram limitações de desempenho preditivo.
- A projeção para 2027 depende da hipótese de estabilidade mensal.

## Conclusão

O estudo demonstrou como ferramentas de análise de dados podem contribuir para a investigação de fenômenos epidemiológicos, permitindo organizar grandes volumes de informações, identificar padrões e produzir indicadores interpretáveis.

A integração entre Microsoft Excel, Power Query e Python possibilitou desenvolver um processo de tratamento, auditoria, análise estatística e visualização de dados, destacando a importância da qualidade da informação e da validação dos modelos antes de sua aplicação em cenários futuros.

## Referência do estudo

**Análise Epidemiológica da Mpox no Brasil entre 2022 e 2026: Estudo de Séries Temporais e Projeção para 2027.**

Trabalho desenvolvido e apresentado no VI Congresso Brasileiro de Ensino, Pesquisa e Extensão (ENSIPEX).

## Autores

- Nicole S. Damaceno: [LinkedIn](https://www.linkedin.com/in/nicole-s-damaceno-182886363/)
- Rafaela De Agustini Ramirez: [LinkedIn](https://www.linkedin.com/in/rafaela-r-5800571ab)
- Kauã Kewen: [LinkedIn](https://www.linkedin.com/in/kauakewen)

## Professora auxiliar
- Luciana de Castro Lugli: https://www.linkedin.com/in/luciana-lugli-49661729b/
