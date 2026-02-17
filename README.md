
# Moore's Law Analysis

Este repositório contém uma implementação em Python para realizar uma **análise empírica da Lei de Moore**, avaliando a evolução do número de transistores em microprocessadores ao longo do tempo e testando a validade da Lei de Moore para dados históricos reais.

## 🚀 Objetivos

- Coletar e organizar dados históricos de contagem de transistores por processador
- Ajustar um modelo de crescimento exponencial através de regressão linear em escala logarítmica
- Calcular métricas como tempo médio de duplicação e coeficiente de determinação (R²)
- Gerar gráficos comparativos e exportar resultados para uso em relatórios ou artigos

## 🧠 Metodologia

O script principal (**main.py**) carrega uma base de dados pública de contagem de transistores por ano, limpa os dados e executa:

- Regressão linear em log10 do número de transistores vs ano
- Cálculo do tempo médio de duplicação de transistores
- Cálculo de coeficiente de determinação (R²)
- Geração de gráfico em escala logarítmica para visualização da tendência

Resultados são impressos no console e o gráfico é salvo localmente em alta resolução.

## 📊 Como usar

1. Clone o repositório:
   ```bash
   git clone https://github.com/vitor-souza-ime/moore.git
````

2. Instale as dependências (Python 3.x):

   ```bash
   pip install pandas numpy matplotlib
   ```
3. Execute o script:

   ```bash
   python main.py
   ```

O programa irá imprimir no terminal os dados ordenados por ano, métricas ajustadas, e gerar o gráfico **lei_de_moore.png** na pasta local.

## 🗂 Estrutura

* **main.py** – script principal que realiza a análise
* **datasets/** – pasta (opcional) para armazenar arquivos CSV com dados históricos
* **outputs/** – pasta (opcional) para gráficos e tabelas geradas

## 📈 Resultado Esperado

O script gera:

* Lista de processadores com ano e número de transistores;
* Tempo médio de duplicação calculado empiricamente;
* Gráfico com ajuste exponencial comparado aos dados reais.

## 📖 Licença

Este projeto está licenciado sob a **MIT License**.



