# Juventude conectada e habilidades computacionais

Material complementar do artigo *Juventude conectada e habilidades computacionais: tempo de uso de smartphones e autorrelato entre jovens de 14 a 24 anos* (UniCesumar, 2026).

## Conteúdo
- `questionario.md`: as 46 perguntas do formulário e suas opções de resposta.
- `analise.py`: script que reproduz os resultados do artigo (índice de 0 a 100, α de Cronbach, correlação de Spearman com IC 95%, sensibilidade sem participantes sem acesso a computador, Kruskal-Wallis, Mann-Whitney e a posse de computador por faixa de tempo).
- `requirements.txt`: dependências (Python 3, pandas, openpyxl, numpy, scipy).

## Como executar
```bash
pip install -r requirements.txt
python analise.py caminho/da/planilha.xlsx
```
A planilha deve ser a exportação original do Google Forms, com todas as 63 respostas na ordem das colunas do formulário. O script exclui as respostas de pessoas com mais de 24 anos (12) e analisa as 51 restantes.

## Dados
Os dados brutos **não** estão neste repositório, pois vêm de jovens, inclusive menores de 18 anos. A publicação de uma versão anonimizada depende do enquadramento ético da pesquisa.

## Critério de pontuação do índice
1 ponto: realiza a tarefa sem ajuda ou dificuldade. 0,5 ponto: realiza com alguma dificuldade, realiza parte das ações ou precisa de algumas orientações. 0 ponto: precisa de ajuda, tem dificuldade acentuada, nunca tentou ou não sabe. A soma é convertida para a escala de 0 a 100. No item sobre criar uma pasta não havia opção intermediária.

## Uso de inteligência artificial
O script e parte do texto do artigo foram elaborados com apoio de inteligência artificial (Claude, da Anthropic), conforme declarado no artigo. Os autores são responsáveis pelo conteúdo.
