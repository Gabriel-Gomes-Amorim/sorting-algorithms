Projeto completo com implementações separadas dos algoritmos e um script para executar os experimentos.

Estrutura:
- algorithms/
    - bubble.py
    - insertion.py
    - selection.py
    - merge.py
    - quick.py
    - shell.py
- run_experiments.py  # executa medições e salva CSVs e gráficos
- README.md

Para executar (em Python 3.8+):
    python run_experiments.py

Observação: para n=10000 os algoritmos quadráticos são pulados por desempenho.
