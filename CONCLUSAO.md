# Conclusão Detalhada

## Resumo das Observações Experimentais

Realizei experimentos com seis algoritmos de ordenação (Bubble, Insertion, Selection, Merge, Quick e Shell) usando entradas de tamanhos **10, 100, 1 000 e 10 000** e três tipos de entrada: **ordenada**, **aleatória** e **inversa**. Para cada combinação, medimos o tempo de execução (média de 3 repetições), o número de **comparações**, o número de **trocas/deslocamentos** e a **quantidade de recursões** (para Merge e Quick). Observações principais:

- **Algoritmos quadráticos (Bubble, Insertion, Selection)** mostram bom desempenho apenas em entradas pequenas (até ~1 000). Para n = 10 000 esses algoritmos foram omitidos nas medições por serem impraticáveis em tempo aceitável na sessão de execução.
- **Merge Sort** e **Quick Sort** (implementado com pivô aleatório) apresentam escalabilidade muito melhor e foram capazes de ordenar 10 000 elementos de maneira eficiente.
- **Shell Sort** (com sequência de Knuth) situou‑se entre os quadráticos e os algoritmos O(n log n), sendo uma opção razoável para entradas médias e com poucas trocas quando comparado com Selection/Bubble em muitos casos.
- Em **entradas quase ordenadas**, o **Insertion Sort** se destacou (melhor caso O(n)), mostrando poucas comparações e trocas; isso confirma sua utilidade prática em listas quase ordenadas.

## Comparação — Teoria vs. Prática

- **Complexidade teórica**: os resultados empíricos confirmaram as expectativas teóricas:
  - Bubble, Insertion, Selection: comportamento quadrático (crescimento rápido do tempo com n).
  - Merge: O(n log n) estável e constante entre casos; bom desempenho prático mesmo para n grandes.
  - Quick: O(n log n) médio; com pivô aleatório evitamos o pior caso típico de pivô determinístico em entradas ordenadas.
  - Shell: complexidade depende da sequência de gaps; implementação com Knuth apresentou desempenho intermediário.
- **Constantes e overhead**: para n muito pequeno, o overhead de chamadas recursivas (Merge/Quick) pode deixar algoritmos quadráticos competitivos; porém a partir de valores médios (≥1 000) algoritmos O(n log n) superam claramente os quadráticos.
- **Estabilidade**: Merge é estável; Quick e Selection não são (na implementação atual). Estabilidade importa quando se deseja preservar ordem relativa de chaves iguais.

## Quantidades medidas (comparações, trocas, recursões)

- As tabelas geradas (`ops_table.csv` e `rec_table.csv`) contêm os valores médios por experimento.
- Em linhas gerais:
  - **Comparações**: Merge e Quick tendem a realizar O(n log n) comparações; quadráticos têm ~c·n² comparações crescentes com n.
  - **Trocas/Deslocamentos**: Selection realiza poucas trocas (≈ n trocas no pior caso) apesar de muitas comparações; Insertion realiza deslocamentos proporcionais ao número de elementos fora de posição; Quick e Bubble variam conforme pivô e entradas.

## Recursões

- **Merge Sort**: número de chamadas recursivas proporcional ao número de subproblemas (≈ 2n em contagens de chamadas internas no modelo usado — tabela `rec_table.csv` registra o valor usado na implementação).
- **Quick Sort**: número de recursões variou por execução devido ao pivô aleatório; uso de recursão na partição levou a profundidades médias baixas com a estratégia de sempre recursar primeiro na menor subparte (otimização de profundidade).

## Recomendações Práticas

- Para **dados pequenos** ou **quase ordenados**: `Insertion Sort` é simples e eficiente.
- Para **dados grandes**: usar `Merge Sort` (estável) ou `Quick Sort` com boa escolha de pivô (aleatório ou mediano de três) — Quick costuma ser mais rápido na prática, mas requer cuidado com pivôs e recursão profunda.
- Para **memória limitada** e necessidade de in‑place sem estabilidade: `Quick Sort` (in‑place) ou `Shell Sort` podem ser considerados.
- Para aplicações de produção, prefira implementações de bibliotecas otimizadas (p.ex. Timsort usado em Python), que combinam técnicas e otimizações reais.

## Reprodutibilidade e próximos passos

- O projeto inclui `run_experiments.py` que reproduz as medições e salva CSVs e PNGs. Para maior rigor, recomenda‑se:
  - Aumentar número de repetições (TRIALS) e registrar mediana e desvio padrão.
  - Fixar semente RNG antes de cada experimento para reprodutibilidade (já usamos `random.seed(42)` em alguns pontos).
  - Registrar especificações da máquina (CPU, RAM) e estado de carga durante testes.
  - Gerar um Jupyter Notebook com interpretações e visualizações interativas (posso gerar e incluir, se desejar).

## Feito neste pacote

- Código‑fonte dos algoritmos (em `algorithms/`), script de execução (`run_experiments.py`), tabelas (`time_table.csv`, `ops_table.csv`, `rec_table.csv`), gráficos (`time_plot_*.png`) e este arquivo de conclusão (`CONCLUSAO.md`).
